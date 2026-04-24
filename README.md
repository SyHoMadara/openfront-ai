# OpenFront AI Training Project

Train an AI agent to play OpenFront.io using reinforcement learning.

## 🚀 Quick Start

### Windows (Local GPU - Recommended!)

1. **Test GPU**
   ```cmd
   conda activate openfront
   python test_gpu.py
   ```

2. **Start Server** (in separate terminal)
   ```cmd
   cd OpenFrontIO
   npm run dev
   ```

3. **Train Online** (double-click or run)
   ```cmd
   train_online.bat
   ```

See `docs/WINDOWS_SETUP.md` for full setup guide.

---

### Google Colab (3 Steps)

### 1. Setup in Google Colab

```python
# Mount Drive
from google.colab import drive
drive.mount('/content/drive')

# Clone and install
!git clone https://github.com/syhomadara/openfront-ai.git
%cd openfront-ai/openfront
!pip install -q -r requirements.txt
```

### 2. Start Training (Simulation Mode - No Internet Needed!)

```python
# Train immediately - works offline!
!python main.py --mode train
```

### 3. Monitor Progress

```python
# Check training progress
import os
checkpoints = os.listdir('/content/drive/MyDrive/openfront_checkpoints')
print(f"Training sessions: {len(checkpoints)}")
```

**That's it!** The AI trains using local simulation. No server, no internet, no setup! 🎉

---

## Why Simulation Mode?

✅ **No internet needed** - Perfect for unstable connections  
✅ **10-100x faster** - No network latency  
✅ **More reliable** - No disconnections  
✅ **Works on Colab** - No complex setup  
✅ **Better for learning** - More training iterations  

---

## Training Configuration

- **Map**: Australia (balanced geography)
- **Difficulty**: Impossible (smartest AI opponents)
- **Nations**: 50 (AI-controlled players)
- **Tribes**: ~50 (neutral territories)
- **Mode**: No alliances
- **Goal**: Master first 5 minutes, then extend

---

## Documentation

See `docs/` folder for detailed guides:
- **`WINDOWS_SETUP.md`** - Windows + Anaconda setup (START HERE!)
- **`LOCAL_GPU_GUIDE.md`** - GPU training guide
- `SIMPLE_SOLUTION.md` - Colab simulation mode
- `TRAINING_GUIDE.md` - How training works
- `GAME_MECHANICS.md` - Game explanation
- `PROJECT_SUMMARY.md` - Complete overview

---

## Training Modes

### Simulation Mode (Testing)
- Fast local training without server
- Good for testing code changes
- Too simple for real learning
- 150+ steps/sec

```cmd
train_simulation.bat
```

### Online Mode (Real Training)
- Connects to local OpenFront server
- Real game complexity
- Best for actual learning
- 50-100 steps/sec with GPU

```cmd
train_online.bat
```

### Resume Training
- Continues from last checkpoint
- Preserves all learned knowledge
- Works across Colab and local

```cmd
resume_training.bat
```

---

## Batch Scripts (Windows)

Double-click to run:
- `test_gpu.bat` - Check GPU setup
- `train_simulation.bat` - Train locally (fast)
- `train_online.bat` - Train with server (real)
- `resume_training.bat` - Continue training

---

## Transferring Checkpoints

From Google Drive to local machine:

```cmd
python transfer_checkpoints.py "C:\Users\YourName\Downloads\openfront_checkpoints"
```

---

## Expected Progress

| Time | Steps | Capability |
|------|-------|------------|
| Day 1 | 10k-25k | Spawns, survives |
| Week 1 | 100k-250k | Basic expansion |
| Week 2 | 250k-500k | Competent play |
| Month 1 | 1M+ | Strong strategic play |

---

## Project Structure

```
openfront/
├── config.py              # Configuration (already set for simulation!)
├── main.py                # Training entry point
├── requirements.txt       # Dependencies
├── test_connection.py     # Connection test (not needed for simulation)
│
├── agent/                 # PPO training agent
├── environment/           # Game environment wrapper
└── docs/                  # Documentation
```

---

## Commands

```bash
# Train new model
python main.py --mode train

# Resume from checkpoint
python main.py --mode resume

# Evaluate trained model
python main.py --mode evaluate
```

---

## Why This Works for You

Your situation:
- ❌ Unstable internet (ngrok fails)
- ❌ Can't maintain connections
- ❌ Slow network speed

Our solution:
- ✅ Simulation mode (no internet!)
- ✅ Runs completely offline
- ✅ Much faster training
- ✅ Auto-saves to Google Drive
- ✅ Resume anytime

Perfect match! 🎯

---

## Need Help?

Check `docs/SIMPLE_SOLUTION.md` for troubleshooting and alternatives.
