# OpenFront AI Training Guide

## Overview

This guide explains how to train an AI to play OpenFront.io, specifically targeting:
- **Map**: Tribes (or Nashan - both are small maps good for learning)
- **Difficulty**: Impossible (hardest AI)
- **Goal**: Master first 5 minutes of gameplay
- **Constraint**: No alliances

## Why These Choices?

### 1. Map Selection: Australia
- **Balanced geography**: Mix of land, water, coastal areas
- **Strategic depth**: Multiple expansion routes
- **Good for learning**: Not too small, not too large
- **Real-world map**: Familiar geography helps with strategy
- **Default nations**: 61 AI opponents for challenge

### 2. Difficulty: Impossible
- **Controls AI intelligence**: How smart the nations play (strategy, timing, decisions)
- **Best teacher**: Learning against smartest opponents creates robust strategies
- **Faster improvement**: Challenging environment accelerates learning
- **Real-world applicable**: Skills transfer to easier difficulties

### 3. Nations vs Tribes (50/50 Balance)
- **50 Nations**: AI-controlled players (Impossible difficulty)
  - Have strategies, build units, attack, defend
  - Provide challenging opponents
  - Force AI to learn optimal play
  
- **50 Tribes**: Neutral territories
  - No AI, just territory to capture
  - Provide early expansion opportunities
  - Allow strategic positioning
  
- **Why 50/50?**
  - Balanced difficulty (not too easy, not too hard)
  - Mix of easy targets and hard opponents
  - Realistic game scenario
  - Good for learning both expansion and combat

### 3. First 5 Minutes Focus
- **Early game mastery**: Most critical phase
- **Faster training**: Shorter episodes = more samples
- **Foundation building**: Good early game leads to good late game
- **Incremental learning**: Master basics before advanced tactics

## Training Method: PPO (Proximal Policy Optimization)

### Why PPO?

1. **Sample Efficiency**: Important when game simulation is slow
2. **Stability**: Reliable convergence without wild swings
3. **Proven Track Record**: Used in Dota 2, StarCraft II AI
4. **Handles Complexity**: Works with partial observability

### Alternative Methods (Not Recommended for Start)

- **DQN**: Less stable, harder to tune
- **A3C**: Requires multiple game instances (resource intensive)
- **MCTS**: Too slow for real-time strategy
- **Imitation Learning**: Requires expert demonstrations

## Google Colab Compatibility

### Yes, It's Possible!

**Challenges:**
- 20-minute runtime limit for continuous execution
- Session disconnections
- Limited GPU time

**Solutions:**
1. **Frequent Checkpointing**: Save every 2 minutes
2. **Resume Capability**: Continue from last checkpoint
3. **Cloud Storage**: Save to Google Drive
4. **Efficient Training**: Optimized hyperparameters

### Colab Setup

```python
# Mount Google Drive
from google.colab import drive
drive.mount('/content/drive')

# Clone repository
!git clone <your-repo-url>
%cd openfront

# Install dependencies
!pip install -r requirements.txt

# Set checkpoint directory to Drive
import os
os.environ['CHECKPOINT_DIR'] = '/content/drive/MyDrive/openfront_checkpoints'
```

### Training Loop for Colab

```python
# Train for 10,000 steps at a time
# Checkpoints save every 2 minutes automatically
!python main.py --mode resume

# Run this cell repeatedly
# Each run continues from last checkpoint
```

## State Representation

### Observation Space

1. **Territory Map** (50x50 downsampled)
   - 0 = empty/neutral
   - 1 = player (you)
   - 2-9 = enemies

2. **Player Stats** (6 values)
   - Gold amount
   - Troop count
   - Tiles owned
   - Border tiles
   - Units built
   - Current tick

3. **Enemy Stats** (3 enemies × 4 values)
   - Territory size
   - Troop count
   - Distance to player
   - Threat level

### Action Space

Simplified discrete actions:
1. **Strategy** (5 options)
   - Defend
   - Expand
   - Attack
   - Build
   - Wait

2. **Direction** (8 options)
   - N, NE, E, SE, S, SW, W, NW

3. **Build Type** (4 options)
   - None
   - City
   - Defense Post
   - Factory

4. **Troop Allocation** (10 options)
   - 0-100% in 10% increments

## Reward Function

Carefully designed to encourage good gameplay:

```python
reward = (
    1.0 * territory_gain +      # Expand territory
    0.5 * gold_income +          # Economic growth
    0.3 * troops_produced +      # Military strength
    0.2 * survival_bonus +       # Stay alive
    0.8 * enemy_damage           # Hurt opponents
)
```

### Why These Weights?

- **Territory (1.0)**: Primary objective
- **Enemy Damage (0.8)**: Aggressive play rewarded
- **Gold (0.5)**: Economic foundation
- **Troops (0.3)**: Military capability
- **Survival (0.2)**: Baseline bonus

## Training Progression

### Phase 1: Survival (First 10k steps)
- Learn to spawn
- Avoid immediate death
- Basic expansion

### Phase 2: Expansion (10k-50k steps)
- Efficient territory growth
- Resource management
- Basic defense

### Phase 3: Combat (50k-200k steps)
- Attack strategies
- Target selection
- Troop management

### Phase 4: Optimization (200k+ steps)
- Advanced tactics
- Timing optimization
- Multi-front warfare

## Expected Timeline

### On Local PC (Mid-range)
- 1 hour: 10k-20k steps
- 1 day: 200k-500k steps
- 1 week: 1M+ steps (competent play)

### On Google Colab (Free Tier)
- Per session (20 min): 2k-5k steps
- Per day (multiple sessions): 20k-50k steps
- 1 week: 150k-350k steps

## Monitoring Progress

### Key Metrics

1. **Episode Reward**: Should increase over time
2. **Survival Time**: Should approach 600 ticks (5 min)
3. **Territory at End**: Should increase
4. **Win Rate**: Track victories

### TensorBoard

```bash
tensorboard --logdir=./tensorboard_logs
```

View at: http://localhost:6006

## Tips for Success

### 1. Start Simple
- Use smallest map (Tribes)
- Focus on 5-minute games
- Master basics before complexity

### 2. Iterate Quickly
- Short episodes = more learning
- Frequent checkpoints = less lost progress
- Monitor metrics = faster debugging

### 3. Adjust Rewards
- If too defensive: increase enemy_damage weight
- If too aggressive: increase survival weight
- If poor economy: increase gold_income weight

### 4. Hardware Optimization
- Use CPU for small models (faster on Colab)
- GPU only if model is large
- Reduce batch_size if memory issues

## Common Issues

### Issue: Agent doesn't spawn
**Solution**: Increase survival reward, ensure spawn action is available

### Issue: Agent dies immediately
**Solution**: Add spawn immunity awareness, increase defense weight

### Issue: Agent doesn't attack
**Solution**: Increase enemy_damage reward, reduce survival weight

### Issue: Training too slow
**Solution**: Reduce max_episode_ticks, use smaller map, simplify state

### Issue: Colab disconnects
**Solution**: Use auto-clicker to keep session alive, save to Drive frequently

## Next Steps After 5-Minute Mastery

1. **Extend Time Horizon**: Train for 10, 15, 20 minutes
2. **Harder Maps**: Move to larger, more complex maps
3. **Multi-Agent**: Train against other AI agents
4. **Advanced Tactics**: Add alliance logic, naval warfare, nukes

## Resources

- OpenFront.io: https://openfront.io
- Stable-Baselines3 Docs: https://stable-baselines3.readthedocs.io
- RL Tutorial: https://spinningup.openai.com

## Questions?

Common questions answered:

**Q: Can I train on my laptop?**
A: Yes, but it will be slower. Colab is recommended.

**Q: How long until the AI is good?**
A: Basic competence: 100k-200k steps. Strong play: 500k-1M steps.

**Q: Can I use this for other maps?**
A: Yes! Just change the map in config.py

**Q: What if I want alliances?**
A: Set `disableAlliances: False` in config and add alliance actions to action space.

**Q: Can I watch the AI play?**
A: Yes, connect to the game server and spectate, or implement rendering.
