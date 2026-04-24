"""Configuration for OpenFront AI training."""

# Game Configuration
GAME_CONFIG = {
    "gameMap": "Australia",  # Good balanced map for training
    "difficulty": "Impossible",  # AI intelligence level (how smart nations play)
    "gameType": "Singleplayer",
    "gameMode": "Free For All",
    "gameMapSize": "Normal",
    
    # Balanced 50/50 configuration for training
    "nations": 50,  # AI-controlled players with full intelligence
    "bots": 0,  # No additional simple bots
    
    # Note: In OpenFront, you typically configure tribes through the game UI
    # For API/programmatic access, tribes may need to be set differently
    # Target: ~50 tribes for balanced gameplay (50 nations + 50 tribes = 100 total opponents)
    # Tribes provide early expansion opportunities while nations provide challenge
    
    "disableAlliances": True,  # No alliances - simplifies action space
    "infiniteGold": False,
    "infiniteTroops": False,
    "instantBuild": False,
    "randomSpawn": False,
    "donateGold": False,
    "donateTroops": False,
}

# Training rationale for 50/50 split:
# - 50 Nations (Impossible difficulty): Challenging AI opponents
# - 50 Tribes: Neutral territories for strategic expansion
# - Total 100 opponents: Good balance for learning
# - Not too easy (all tribes) or too hard (all nations)

# Training Configuration
TRAINING_CONFIG = {
    # Focus on first 5 minutes (300 seconds)
    # At ~2 ticks/second, that's ~600 ticks
    "max_episode_ticks": 600,
    
    # Checkpoint every 2 minutes for Colab
    "checkpoint_interval_seconds": 120,
    
    # Training parameters
    "total_timesteps": 1_000_000,  # Adjust based on progress
    "learning_rate": 3e-4,
    "batch_size": 64,
    "n_steps": 2048,
    
    # Reward shaping for first 5 minutes
    "reward_weights": {
        "territory_gain": 1.0,
        "gold_income": 0.5,
        "troops_produced": 0.3,
        "survival": 0.2,
        "enemy_damage": 0.8,
    }
}

# Game Server Configuration
SERVER_CONFIG = {
    # Direct connection to OpenFront.io
    # WebSocket endpoint uses worker routing: /w0, /w1, etc.
    # Try worker 0 first (most common)
    "url": "wss://api.openfront.io/w0",
    
    # Username for your AI
    "username": "AI_Agent",
    "clanTag": None,
    
    # No token needed for guest play
    "token": None,
    
    # Low bandwidth optimizations
    "compress_messages": True,
    "reconnect_on_disconnect": True,
    "max_reconnect_attempts": 3,
    "connection_timeout": 30,
}

# Checkpoint Configuration
CHECKPOINT_CONFIG = {
    "save_dir": "./checkpoints",
    "model_name": "openfront_ppo",
    "save_freq": 10000,  # Save every N steps
    "keep_last_n": 5,  # Keep last 5 checkpoints
}
