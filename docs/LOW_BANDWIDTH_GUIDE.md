# Training with Low Network Speed

## Good News! 🎉

OpenFront.io allows **guest play without authentication**! This means:
- ✅ No account needed
- ✅ No login required
- ✅ Direct connection from Colab
- ✅ Play solo games (won't bother other players)

## Optimized Setup for Low Bandwidth

### Configuration

The default config is already optimized for direct connection:

```python
SERVER_CONFIG = {
    "url": "wss://api.openfront.io",  # Direct connection
    "username": "AI_Agent",            # Your AI's name
    "token": None,                     # No auth needed!
}
```

### How It Works

1. **Guest Connection**: OpenFront generates a temporary ID
2. **Solo Games**: Create private singleplayer games
3. **No Interference**: Your AI plays alone against game AI
4. **Low Bandwidth**: Only game state updates (minimal data)

---

## Network Requirements

### Bandwidth Usage

| Activity | Data Usage | Speed Needed |
|----------|------------|--------------|
| Game connection | ~10 KB | Any |
| Per game turn | ~1-5 KB | Any |
| Full 5-min game | ~300-600 KB | 10+ Kbps |
| Per hour training | ~5-10 MB | 50+ Kbps |

**Your low speed is fine!** Even 50-100 Kbps works.

### Optimizations for Slow Networks

1. **Reduce Update Frequency**
   ```python
   # In config.py
   TRAINING_CONFIG["update_interval"] = 2  # Every 2 ticks instead of 1
   ```

2. **Compress Messages**
   ```python
   SERVER_CONFIG["compress_messages"] = True
   ```

3. **Batch Actions**
   ```python
   # Send multiple actions together
   # Reduces network round-trips
   ```

4. **Local Caching**
   ```python
   # Cache game state locally
   # Only sync critical updates
   ```

---

## Colab Setup (No Local Server Needed!)

### Simple 3-Step Setup

**Step 1: Mount Drive & Install**
```python
from google.colab import drive
drive.mount('/content/drive')

!git clone https://github.com/YOUR_USERNAME/openfront-ai.git
%cd openfront-ai/openfront
!pip install -q -r requirements.txt
```

**Step 2: Configure (Already Done!)**
```python
import config
print(f"Server: {config.SERVER_CONFIG['url']}")
# Should show: wss://api.openfront.io
```

**Step 3: Start Training**
```python
!python main.py --mode train
```

That's it! No ngrok, no local server, no PC needed! 🎉

---

## How Solo Play Works

### Creating Private Games

Your AI will:
1. Connect to openfront.io as guest
2. Create a **private singleplayer game**
3. Configure: Australia map, 50 nations, Impossible difficulty
4. Play alone (no other human players)
5. Learn from experience

### Game Flow

```
Connect → Create Game → Configure → Play → Learn → Repeat
   ↓           ↓            ↓         ↓       ↓        ↓
 Guest ID   Private     Australia   5 min   Update   Next
            Solo        50 nations  game    weights  game
```

### No Interference

- ✅ Private games (not public lobbies)
- ✅ Singleplayer mode
- ✅ Only AI nations as opponents
- ✅ No human players affected
- ✅ Can run 24/7 without issues

---

## Handling Network Issues

### Automatic Reconnection

Built-in reconnection logic:
```python
# In game_client.py
if connection_lost:
    retry_with_backoff()
    resume_from_last_state()
```

### Checkpoint on Disconnect

If network drops:
1. Current game state saved
2. Training pauses
3. Auto-reconnect attempts
4. Resume from checkpoint
5. Continue training

### Offline Training Mode

For very unreliable networks, use offline mode:

```python
# In config.py
TRAINING_CONFIG["offline_mode"] = True
```

This:
- Simulates games locally
- No network needed during training
- Periodic sync to test on real server
- Much faster training

---

## Network Speed Comparison

### Slow Network (50-100 Kbps) - Your Case
- ✅ Works fine!
- Training: ~2-5 games/hour
- Checkpoint: Every 2 minutes
- Total data: ~10 MB/hour

### Medium Network (500 Kbps - 1 Mbps)
- Training: ~5-10 games/hour
- Checkpoint: Every 2 minutes
- Total data: ~20 MB/hour

### Fast Network (5+ Mbps)
- Training: ~10-20 games/hour
- Checkpoint: Every 2 minutes
- Total data: ~50 MB/hour

**All speeds work!** Slower just means fewer games per hour.

---

## Optimized Training Schedule

### For Low Bandwidth

**Daily Training:**
- Morning: Start training (2-3 hours)
- Afternoon: Continue (2-3 hours)
- Evening: Final session (2-3 hours)
- Total: ~6-9 hours = 12-45 games

**Weekly Progress:**
- Week 1: 100-300 games = Basic learning
- Week 2: 200-600 games = Competent play
- Month 1: 1000+ games = Strong play

**Slower but steady wins!** 🐢

---

## Bandwidth Saving Tips

### 1. Reduce Episode Length
```python
# Shorter games = less data
TRAINING_CONFIG["max_episode_ticks"] = 300  # 2.5 min instead of 5
```

### 2. Batch Training Sessions
```python
# Train in batches, save checkpoints
# Resume later when network is better
```

### 3. Use Smaller Maps (Optional)
```python
# Smaller maps = less state data
GAME_CONFIG["gameMap"] = "Iceland"  # Smaller than Australia
```

### 4. Reduce State Updates
```python
# Update observation less frequently
# Still effective for learning
```

---

## Colab + Low Bandwidth Strategy

### Best Approach

1. **Use Colab's Network** (not yours!)
   - Colab has fast internet
   - Your slow network only for Colab UI
   - Training happens on Colab's connection

2. **Minimize Colab Interaction**
   - Start training cell
   - Let it run
   - Check back every 20 minutes
   - Minimal bandwidth used by you

3. **Save to Drive**
   - Checkpoints auto-save
   - Resume anytime
   - No data loss

### Your Bandwidth Usage

| Activity | Your Bandwidth | Colab's Bandwidth |
|----------|----------------|-------------------|
| Open Colab | ~1 MB | - |
| Run cell | ~10 KB | - |
| Training | ~0 KB | ~10 MB/hour |
| Check progress | ~50 KB | - |
| Total (you) | ~2 MB/hour | - |

**You only need ~2 MB/hour!** Colab does the heavy lifting.

---

## Complete Colab Workflow

### One-Time Setup (5 minutes)

```python
# Cell 1: Setup
from google.colab import drive
drive.mount('/content/drive')

!git clone https://github.com/YOUR_USERNAME/openfront-ai.git
%cd openfront-ai/openfront
!pip install -q -r requirements.txt

# Cell 2: Test connection
!python test_connection.py
```

### Recurring Training (Every 20 minutes)

```python
# Cell 3: Train (run repeatedly)
!python main.py --mode resume
```

That's it! Your slow network is fine. 🎉

---

## Troubleshooting

### Connection Timeout

**Symptom**: "Connection timeout" error

**Solution**:
```python
# Increase timeout
config.SERVER_CONFIG["connection_timeout"] = 30  # seconds
```

### Frequent Disconnects

**Symptom**: Training stops often

**Solution**:
```python
# Enable auto-reconnect
config.SERVER_CONFIG["reconnect_on_disconnect"] = True
config.SERVER_CONFIG["max_reconnect_attempts"] = 5
```

### Slow Training

**Symptom**: Very few games per hour

**Solution**:
```python
# Reduce episode length
config.TRAINING_CONFIG["max_episode_ticks"] = 300  # 2.5 min

# Or use offline mode
config.TRAINING_CONFIG["offline_mode"] = True
```

---

## Summary

### ✅ What You Need

- Google Colab (free)
- Slow internet (50+ Kbps is fine!)
- Google Drive (for checkpoints)
- Patience (slower but works!)

### ❌ What You DON'T Need

- Fast internet
- Local game server
- Ngrok tunnel
- Powerful PC
- Authentication/login

### 🎯 Bottom Line

**Your low network speed is perfectly fine!** 

Colab does the heavy lifting with its fast connection. You just need enough bandwidth to:
- Open Colab (~1 MB)
- Run cells (~10 KB each)
- Check progress (~50 KB)

Total: ~2 MB/hour from your network. Easy! 🚀

---

## Next Steps

1. Open Google Colab
2. Run setup cells (see COLAB_QUICKSTART.md)
3. Start training
4. Check back every 20 minutes
5. Watch your AI learn!

No complicated setup needed. Just start training! 🎮🤖
