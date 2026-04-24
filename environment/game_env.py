"""OpenFront game environment wrapper for RL training."""

import gymnasium as gym
import numpy as np
from gymnasium import spaces
from typing import Dict, Any, Tuple, Optional
import json


class OpenFrontEnv(gym.Env):
    """
    Custom Environment for OpenFront game.
    
    Observation Space:
        - Territory map (grid)
        - Player stats (gold, troops, tiles owned)
        - Enemy positions and strengths
        - Available actions mask
    
    Action Space:
        - Spawn location (discrete)
        - Attack direction (discrete)
        - Build structure type and location
        - Troop allocation
    """
    
    metadata = {"render_modes": ["human"]}
    
    def __init__(self, game_config: Dict[str, Any], max_ticks: int = 600, simulation_mode: bool = True):
        super().__init__()
        
        self.game_config = game_config
        self.max_ticks = max_ticks
        self.current_tick = 0
        self.simulation_mode = simulation_mode  # If True, simulate locally without server
        
        # Map dimensions (Australia is approximately 400x300)
        self.map_width = 400
        self.map_height = 300
        
        # Game client for online mode
        self.game_client = None
        if not simulation_mode:
            from .game_client import GameClient
            from config import SERVER_CONFIG
            
            self.game_client = GameClient(
                server_url=SERVER_CONFIG["url"],
                username=SERVER_CONFIG["username"],
                clan_tag=SERVER_CONFIG.get("clanTag"),
                player_id=SERVER_CONFIG.get("player_id")
            )
            
            # Register callbacks
            self.game_client.on_turn(self._on_turn_update)
            self.game_client.on_start(self._on_game_start)
        
        # Define observation space
        # Simplified state representation
        self.observation_space = spaces.Dict({
            # Territory ownership (0=empty, 1=player, 2-9=enemies)
            "territory_map": spaces.Box(
                low=0, high=9, 
                shape=(self.map_height // 4, self.map_width // 4),  # Downsampled
                dtype=np.uint8
            ),
            # Player stats
            "player_stats": spaces.Box(
                low=0, high=np.inf,
                shape=(6,),  # [gold, troops, tiles, border_tiles, units, tick]
                dtype=np.float32
            ),
            # Enemy stats (top 3 enemies)
            "enemy_stats": spaces.Box(
                low=0, high=np.inf,
                shape=(3, 4),  # [tiles, troops, distance, threat_level]
                dtype=np.float32
            ),
        })
        
        # Define action space
        # Simplified discrete actions
        self.action_space = spaces.MultiDiscrete([
            5,   # Strategy: 0=defend, 1=expand, 2=attack, 3=build, 4=wait
            8,   # Direction: N, NE, E, SE, S, SW, W, NW
            4,   # Build type: 0=none, 1=city, 2=defense, 3=factory
            10,  # Troop allocation: 0-9 (percentage * 10)
        ])
        
        self.game_state = None
        self.player_id = None
        
    def reset(self, seed: Optional[int] = None, options: Optional[Dict] = None) -> Tuple[Dict, Dict]:
        """Reset the environment to initial state."""
        super().reset(seed=seed)
        
        self.current_tick = 0
        self.game_state = self._initialize_game()
        
        observation = self._get_observation()
        info = {"tick": self.current_tick}
        
        return observation, info
    
    def step(self, action: np.ndarray) -> Tuple[Dict, float, bool, bool, Dict]:
        """Execute one step in the environment."""
        self.current_tick += 1
        
        # Parse action
        strategy, direction, build_type, troop_alloc = action
        
        # Execute action in game
        self._execute_action(strategy, direction, build_type, troop_alloc)
        
        # Get new observation
        observation = self._get_observation()
        
        # Calculate reward
        reward = self._calculate_reward()
        
        # Check if episode is done
        terminated = self._is_terminated()
        truncated = self.current_tick >= self.max_ticks
        
        info = {
            "tick": self.current_tick,
            "territory": self._get_territory_count(),
            "gold": self._get_gold(),
        }
        
        return observation, reward, terminated, truncated, info
    
    def _initialize_game(self) -> Dict:
        """Initialize game connection and state."""
        if not self.simulation_mode and self.game_client:
            # Connect to real server
            print("Connecting to OpenFront server...")
            success = self.game_client.connect(self.game_config)
            
            if not success:
                print("Failed to connect to server, falling back to simulation")
                self.simulation_mode = True
            else:
                print("Connected to server successfully!")
                # Wait for game to start
                import time
                timeout = 30
                start_time = time.time()
                while not self.game_client.game_started and time.time() - start_time < timeout:
                    time.sleep(0.5)
                
                if not self.game_client.game_started:
                    print("Game did not start in time, falling back to simulation")
                    self.simulation_mode = True
        
        # Return initial state (simulation or from server)
        return {
            "map": np.zeros((self.map_height, self.map_width), dtype=np.uint8),
            "player": {
                "gold": 100,
                "troops": 10,
                "tiles": 1,
                "border_tiles": 4,
                "units": 0,
            },
            "enemies": [],
        }
    
    def _get_observation(self) -> Dict:
        """Get current observation from game state."""
        # Downsample territory map
        territory_map = self._downsample_map(self.game_state["map"])
        
        # Player stats
        player = self.game_state["player"]
        player_stats = np.array([
            player["gold"],
            player["troops"],
            player["tiles"],
            player["border_tiles"],
            player["units"],
            self.current_tick,
        ], dtype=np.float32)
        
        # Enemy stats (top 3 by territory)
        enemy_stats = self._get_enemy_stats()
        
        return {
            "territory_map": territory_map,
            "player_stats": player_stats,
            "enemy_stats": enemy_stats,
        }
    
    def _downsample_map(self, map_data: np.ndarray) -> np.ndarray:
        """Downsample map for observation space."""
        # Simple 4x4 pooling
        h, w = map_data.shape
        new_h, new_w = h // 4, w // 4
        downsampled = np.zeros((new_h, new_w), dtype=np.uint8)
        
        for i in range(new_h):
            for j in range(new_w):
                block = map_data[i*4:(i+1)*4, j*4:(j+1)*4]
                # Take most common value in block
                downsampled[i, j] = np.bincount(block.flatten()).argmax()
        
        return downsampled
    
    def _get_enemy_stats(self) -> np.ndarray:
        """Get stats for top 3 enemies."""
        enemies = self.game_state.get("enemies", [])
        
        # Pad to 3 enemies
        enemy_stats = np.zeros((3, 4), dtype=np.float32)
        
        for i, enemy in enumerate(enemies[:3]):
            enemy_stats[i] = [
                enemy.get("tiles", 0),
                enemy.get("troops", 0),
                enemy.get("distance", 999),
                enemy.get("threat", 0),
            ]
        
        return enemy_stats
    
    def _execute_action(self, strategy: int, direction: int, 
                       build_type: int, troop_alloc: int):
        """Execute the chosen action in the game."""
        if not self.simulation_mode and self.game_client and self.game_client.connected:
            # Send action to real server
            if strategy == 0:  # Defend
                # Focus on defensive structures
                pass
            elif strategy == 1:  # Expand
                # Try to capture nearby tiles
                if self.current_tick == 0:
                    # Spawn at a random tile
                    self.game_client.spawn(tile=0)
            elif strategy == 2:  # Attack
                # Attack nearest enemy
                self.game_client.attack(target_id=None, troops=troop_alloc * 10)
            elif strategy == 3:  # Build
                # Build structure
                if build_type == 1:
                    self.game_client.build_unit("city", tile=0)
                elif build_type == 2:
                    self.game_client.build_unit("defense", tile=0)
                elif build_type == 3:
                    self.game_client.build_unit("factory", tile=0)
        else:
            # Simulation mode - update mock state
            if strategy == 1:  # Expand
                self.game_state["player"]["tiles"] += 1
                self.game_state["player"]["gold"] += 5
            elif strategy == 2:  # Attack
                self.game_state["player"]["troops"] -= troop_alloc
            elif strategy == 3:  # Build
                self.game_state["player"]["gold"] -= 50
    
    def _calculate_reward(self) -> float:
        """Calculate reward for current state."""
        from config import TRAINING_CONFIG
        weights = TRAINING_CONFIG["reward_weights"]
        
        reward = 0.0
        
        # Territory gain
        territory_change = self._get_territory_change()
        reward += weights["territory_gain"] * territory_change
        
        # Gold income
        gold_rate = self._get_gold_rate()
        reward += weights["gold_income"] * gold_rate / 100
        
        # Troops produced
        troop_change = self._get_troop_change()
        reward += weights["troops_produced"] * troop_change / 10
        
        # Survival bonus
        if self._is_alive():
            reward += weights["survival"]
        
        # Enemy damage
        enemy_damage = self._get_enemy_damage()
        reward += weights["enemy_damage"] * enemy_damage / 10
        
        return reward
    
    def _is_terminated(self) -> bool:
        """Check if episode is terminated (player defeated)."""
        return not self._is_alive()
    
    def _is_alive(self) -> bool:
        """Check if player is still alive."""
        return self.game_state["player"]["tiles"] > 0
    
    def _get_territory_count(self) -> int:
        """Get current territory count."""
        return self.game_state["player"]["tiles"]
    
    def _get_gold(self) -> float:
        """Get current gold amount."""
        return self.game_state["player"]["gold"]
    
    def _get_territory_change(self) -> int:
        """Get territory change since last step."""
        # Track previous territory
        if not hasattr(self, '_prev_territory'):
            self._prev_territory = self._get_territory_count()
            return 0
        
        current = self._get_territory_count()
        change = current - self._prev_territory
        self._prev_territory = current
        return change
    
    def _get_gold_rate(self) -> float:
        """Get gold income rate."""
        # Simplified: gold per tile
        return self._get_territory_count() * 0.5
    
    def _get_troop_change(self) -> int:
        """Get troop count change."""
        if not hasattr(self, '_prev_troops'):
            self._prev_troops = self.game_state["player"]["troops"]
            return 0
        
        current = self.game_state["player"]["troops"]
        change = current - self._prev_troops
        self._prev_troops = current
        return change
    
    def _get_enemy_damage(self) -> float:
        """Estimate damage dealt to enemies."""
        # Track enemy territory loss
        return 0.0  # Placeholder
    
    def render(self):
        """Render the environment (optional)."""
        pass
    
    def close(self):
        """Clean up resources."""
        if self.game_client:
            self.game_client.disconnect()
    
    def _on_turn_update(self, turn_data: Dict):
        """Callback for turn updates from server."""
        # Update game state from server data
        self.current_tick = turn_data.get("turnNumber", self.current_tick)
        # Parse turn data and update self.game_state
        # This would need to parse the actual OpenFront turn format
    
    def _on_game_start(self, game_info: Dict):
        """Callback for game start from server."""
        print(f"Game started: {game_info.get('gameID')}")
