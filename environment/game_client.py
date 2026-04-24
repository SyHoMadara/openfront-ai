"""WebSocket client for connecting to OpenFront game server."""

import json
import websocket
import threading
from typing import Dict, Any, Callable, Optional
import time
import uuid
import requests


class GameClient:
    """
    Client for connecting to OpenFront game server via WebSocket.
    Handles game state synchronization and action execution.
    
    Can use browser authentication (cookies/tokens) for direct connection.
    """
    
    def __init__(self, server_url: str, username: str, clan_tag: Optional[str] = None, 
                 player_id: Optional[str] = None, cookies: Optional[str] = None):
        self.server_url = server_url
        self.username = username
        self.clan_tag = clan_tag
        self.player_id = player_id  # UUID from browser localStorage
        self.cookies = cookies  # Cookies from browser
        
        self.ws = None
        self.game_state = {}
        self.game_id = None
        self.client_id = None
        self.turn_number = 0
        self.worker_id = 0  # Default to worker 0
        
        self.connected = False
        self.game_started = False
        
        self._callbacks = {
            "turn": [],
            "start": [],
            "error": [],
        }
        
    def connect(self, game_config: Dict[str, Any]) -> bool:
        """Connect to game server and create/join game."""
        try:
            # Step 1: Create game via REST API
            game_id = self._create_game_via_api(game_config)
            if not game_id:
                print("Failed to create game")
                return False
            
            self.game_id = game_id
            print(f"Game created: {game_id}")
            
            # Step 2: Connect WebSocket
            ws_url = f"{self.server_url}/w{self.worker_id}"
            print(f"Connecting to WebSocket: {ws_url}")
            
            # Add cookies to WebSocket headers if available
            headers = {}
            if self.cookies:
                headers['Cookie'] = self.cookies
            
            self.ws = websocket.WebSocketApp(
                ws_url,
                on_message=self._on_message,
                on_error=self._on_error,
                on_close=self._on_close,
                on_open=self._on_open,
                header=headers if headers else None
            )
            
            # Start WebSocket in separate thread
            self.ws_thread = threading.Thread(target=self.ws.run_forever)
            self.ws_thread.daemon = True
            self.ws_thread.start()
            
            # Wait for connection
            timeout = 10
            start_time = time.time()
            while not self.connected and time.time() - start_time < timeout:
                time.sleep(0.1)
            
            if not self.connected:
                return False
            
            # Step 3: Join the game
            self._join_game(game_config)
            
            return True
            
        except Exception as e:
            print(f"Connection error: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def _create_game_via_api(self, game_config: Dict[str, Any]) -> Optional[str]:
        """Create a game via REST API and return game ID."""
        try:
            # Generate game ID
            game_id = self._generate_game_id()
            
            # Prepare API request
            api_url = self.server_url.replace('wss://', 'https://').replace('ws://', 'http://')
            create_url = f"{api_url}/w{self.worker_id}/api/create_game/{game_id}"
            
            headers = {
                'Content-Type': 'application/json',
            }
            
            # Add cookies if available
            cookies_dict = {}
            if self.cookies:
                for cookie in self.cookies.split('; '):
                    if '=' in cookie:
                        key, value = cookie.split('=', 1)
                        cookies_dict[key] = value
            
            # Create game
            response = requests.post(
                create_url,
                json=game_config,
                headers=headers,
                cookies=cookies_dict if cookies_dict else None,
                timeout=10
            )
            
            if response.status_code == 200:
                print(f"Game created successfully: {game_id}")
                return game_id
            else:
                print(f"Failed to create game: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            print(f"Error creating game: {e}")
            return None
    
    def disconnect(self):
        """Disconnect from game server."""
        if self.ws:
            self.ws.close()
        self.connected = False
        self.game_started = False
    
    def send_intent(self, intent: Dict[str, Any]):
        """Send an intent (action) to the game server."""
        if not self.connected:
            return False
        
        message = {
            "type": "intent",
            "intent": intent
        }
        
        self.ws.send(json.dumps(message))
        return True
    
    def spawn(self, tile: int):
        """Send spawn intent."""
        return self.send_intent({
            "type": "spawn",
            "tile": tile
        })
    
    def attack(self, target_id: Optional[str], troops: Optional[int]):
        """Send attack intent."""
        return self.send_intent({
            "type": "attack",
            "targetID": target_id,
            "troops": troops
        })
    
    def build_unit(self, unit_type: str, tile: int):
        """Send build unit intent."""
        return self.send_intent({
            "type": "build_unit",
            "unit": unit_type,
            "tile": tile
        })
    
    def on_turn(self, callback: Callable):
        """Register callback for turn updates."""
        self._callbacks["turn"].append(callback)
    
    def on_start(self, callback: Callable):
        """Register callback for game start."""
        self._callbacks["start"].append(callback)
    
    def on_error(self, callback: Callable):
        """Register callback for errors."""
        self._callbacks["error"].append(callback)
    
    def _on_open(self, ws):
        """WebSocket connection opened."""
        print("Connected to game server")
        self.connected = True
    
    def _on_message(self, ws, message):
        """Handle incoming WebSocket message."""
        try:
            data = json.loads(message)
            msg_type = data.get("type")
            
            if msg_type == "turn":
                self._handle_turn(data)
            elif msg_type == "start":
                self._handle_start(data)
            elif msg_type == "lobby_info":
                self._handle_lobby_info(data)
            elif msg_type == "error":
                self._handle_error(data)
            elif msg_type == "ping":
                self._handle_ping()
                
        except Exception as e:
            print(f"Error handling message: {e}")
    
    def _on_error(self, ws, error):
        """Handle WebSocket error."""
        print(f"WebSocket error: {error}")
        for callback in self._callbacks["error"]:
            callback(error)
    
    def _on_close(self, ws, close_status_code, close_msg):
        """WebSocket connection closed."""
        print(f"Connection closed: {close_status_code} - {close_msg}")
        self.connected = False
    
    def _join_game(self, game_config: Dict[str, Any]):
        """Join or create a game (works as guest without authentication)."""
        # Generate game ID
        game_id = self._generate_game_id()
        
        # Use provided token or generate guest token
        token = self.token if self.token else self._generate_dev_token()
        
        join_message = {
            "type": "join",
            "token": token,
            "gameID": game_id,
            "username": self.username,
            "clanTag": self.clan_tag,
            "cosmetics": None,
            "turnstileToken": None,  # Not needed for guest play
        }
        
        print(f"Joining game as guest: {game_id}")
        print(f"Username: {self.username}")
        self.ws.send(json.dumps(join_message))
        
        # Wait a bit for lobby info
        time.sleep(1)
        
        # Send game configuration (if lobby creator)
        if self.client_id:
            config_message = {
                "type": "intent",
                "intent": {
                    "type": "update_game_config",
                    "config": game_config
                }
            }
            self.ws.send(json.dumps(config_message))
            print("Game configuration sent")
    
    def _generate_game_id(self) -> str:
        """Generate a random game ID (8 characters, alphanumeric)."""
        import random
        import string
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
    
    def _generate_dev_token(self) -> str:
        """Generate a development token (UUID format)."""
        return str(uuid.uuid4())
    
    def _handle_turn(self, data: Dict):
        """Handle turn update."""
        turn = data.get("turn", {})
        self.turn_number = turn.get("turnNumber", 0)
        
        # Process intents and update game state
        # This is where we'd parse the game state from turn data
        
        for callback in self._callbacks["turn"]:
            callback(turn)
    
    def _handle_start(self, data: Dict):
        """Handle game start."""
        self.game_started = True
        game_info = data.get("gameStartInfo", {})
        self.game_id = game_info.get("gameID")
        self.client_id = data.get("myClientID")
        
        print(f"Game started: {self.game_id}")
        
        for callback in self._callbacks["start"]:
            callback(game_info)
    
    def _handle_lobby_info(self, data: Dict):
        """Handle lobby information."""
        lobby = data.get("lobby", {})
        self.game_id = lobby.get("gameID")
        self.client_id = data.get("myClientID")
        
        print(f"Joined lobby: {self.game_id}")
    
    def _handle_error(self, data: Dict):
        """Handle error message."""
        error = data.get("error")
        message = data.get("message", "")
        print(f"Game error: {error} - {message}")
        
        for callback in self._callbacks["error"]:
            callback({"error": error, "message": message})
    
    def _handle_ping(self):
        """Respond to ping."""
        self.ws.send(json.dumps({"type": "ping"}))
