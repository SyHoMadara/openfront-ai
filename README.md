# OpenFront AI Training Project

This project trains an AI agent to play OpenFront.io using reinforcement learning.

## Overview

OpenFront is a real-time strategy game focused on territorial control. The AI will learn to:
- Expand territory efficiently
- Manage resources (gold, troops)
- Build strategic structures
- Attack and defend optimally
- Play without forming alliances (as per requirements)
- Compete against AI nations on Impossible difficulty

## Training Configuration

- **Map**: Australia (good balanced map with land, water, and strategic points)
- **Difficulty**: Impossible (controls how smart AI nations play)
- **Nations**: 50 (AI-controlled opponents with full intelligence)
- **Tribes**: ~50 (neutral territories for expansion - configured in game)
- **Total Opponents**: ~100 (50 smart AI + 50 neutral territories)
- **Mode**: No alliances
- **Initial Goal**: Master first 5 minutes of gameplay

### Why 50/50 Split?

This balanced configuration provides:
- **Challenge**: 50 Impossible AI nations force optimal play
- **Opportunity**: 50 tribes allow strategic expansion
- **Learning**: Mix of easy targets (tribes) and hard opponents (nations)
- **Realism**: Similar to actual multiplayer games

## Setup

1. Python virtual environment is already initialized
2. Install dependencies: `pip install -r requirements.txt`
3. **No game server setup needed!** Connects directly to openfront.io

## Google Colab Compatibility

✅ **Yes! Fully compatible and optimized for Colab**

- Connects directly to openfront.io (no local server needed)
- Works with low bandwidth (only ~2 MB/hour from your network)
- Checkpoint saving every 2-3 minutes
- Auto-resume from last checkpoint
- Guest play (no authentication required)

**See SIMPLE_START.md for 3-step setup!**

## Project Structure

- `main.py` - Entry point
- `agent/` - RL agent implementation
- `environment/` - Game environment wrapper
- `training/` - Training loop and checkpoints
- `config.py` - Configuration
