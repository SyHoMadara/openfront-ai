# Google Colab Quick Start

## 5-Minute Setup for Training from Colab

### Prerequisites

**On Your PC:**
1. OpenFront game server running
2. Ngrok tunnel active

**Quick Setup:**
```bash
# Terminal 1: Start game server
cd OpenFrontIO
npm run dev

# Terminal 2: Create ngrok tunnel
ngrok http 8080
# Copy the URL: wss://YOUR-ID.ngrok.io
```

---

## Colab Setup (Copy-Paste These Cells)

### Cell 1: Mount Drive & Clone Repo
```python
# Mount Google Drive
from google.colab import drive
drive.mount('/content/drive')

# Clone your repository
!git clone https://github.com/YOUR_USERNAME/openfront-ai.git
%cd openfront-ai/openfront

# Install dependencies
!pip install -q -r requirements.txt
```

### Cell 2: Configure Connection
```python
import config

# IMPORTANT: Replace with your ngrok URL
NGROK_URL = "wss://YOUR-NGROK-ID.ngrok.io"  # ⚠️ CHANGE THIS!

config.SERVER_CONFIG['url'] = NGROK_URL
config.CHECKPOINT_CONFIG['save_dir'] = '/content/drive/MyDrive/openfront_checkpoints'

print(f"Server: {config.SERVER_CONFIG['url']}")
print(f"Checkpoints: {config.CHECKPOINT_CONFIG['save_dir']}")
```

### Cell 3: Test Connection
```python
# Test if connection works
!python test_connection.py
```

If you see "✅ Connection test PASSED", continue to training!

### Cell 4: Start Training
```python
# This will train for ~15-18 minutes, then auto-save
# Run this cell repeatedly to continue training
!python main.py --mode resume
```

### Cell 5: Check Progress
```python
import os

checkpoint_dir = '/content/drive/MyDrive/openfront_checkpoints'
if os.path.exists(checkpoint_dir):
    checkpoints = [f for f in os.listdir(checkpoint_dir) if f.endswith('.zip')]
    print(f"Total checkpoints: {len(checkpoints)}")
    
    if checkpoints:
        latest = max(checkpoints, key=lambda x: os.path.getctime(os.path.join(checkpoint_dir, x)))
        print(f"Latest: {latest}")
        
        # Extract timestep
        timestep = latest.replace('checkpoint_', '').replace('.zip', '')
        print(f"Training steps: {timestep}")
else:
    print("No checkpoints yet")
```

### Cell 6: View TensorBoard (Optional)
```python
%load_ext tensorboard
%tensorboard --logdir ./tensorboard_logs
```

---

## Troubleshooting

### ❌ Connection Failed

**Check:**
1. Is game server running? (`npm run dev`)
2. Is ngrok running? (`ngrok http 8080`)
3. Did you copy the correct ngrok URL?
4. Did you use `wss://` (not `ws://`)?

**Fix:**
```python
# Update the URL and try again
config.SERVER_CONFIG['url'] = "wss://YOUR-NEW-NGROK-ID.ngrok.io"
!python test_connection.py
```

### ❌ Import Errors

**Fix:**
```python
# Reinstall dependencies
!pip install -q --upgrade -r requirements.txt
```

### ❌ Checkpoints Not Saving

**Fix:**
```python
# Verify Drive is mounted
from google.colab import drive
drive.mount('/content/drive', force_remount=True)

# Check directory exists
import os
os.makedirs('/content/drive/MyDrive/openfront_checkpoints', exist_ok=True)
```

---

## Training Workflow

### Daily Routine

1. **Morning**: Start game server + ngrok on PC
2. **Open Colab**: Run training cell
3. **Every 20 min**: Re-run training cell (continues from checkpoint)
4. **Evening**: Check progress, adjust if needed

### Weekly Routine

1. **Monday**: Review last week's progress
2. **Mid-week**: Adjust hyperparameters if needed
3. **Friday**: Evaluate model performance
4. **Weekend**: Analyze results, plan next week

---

## Expected Progress

| Time | Steps | Capability |
|------|-------|------------|
| Day 1 | 10k-25k | Spawns, survives |
| Week 1 | 100k-250k | Basic expansion |
| Week 2 | 250k-500k | Competent play |
| Month 1 | 1M+ | Strong strategic play |

---

## Tips for Success

### 1. Keep PC Awake
- Disable sleep mode
- Keep game server running
- Keep ngrok tunnel active

### 2. Monitor Regularly
- Check Colab every 15-20 minutes
- Re-run training cell when needed
- Watch for errors

### 3. Save Progress
- Checkpoints auto-save to Drive
- Don't delete checkpoint folder
- Keep last 5-10 checkpoints

### 4. Adjust as Needed
- If training too slow: reduce `max_episode_ticks`
- If out of memory: reduce `batch_size`
- If not learning: adjust reward weights

---

## Alternative: No PC Required

If you don't want to keep your PC on:

### Option 1: Use Official Server
```python
config.SERVER_CONFIG['url'] = 'wss://api.openfront.io'
# Note: May need authentication token
```

### Option 2: Simulation Mode (Advanced)
- Implement game simulation in Python
- No network connection needed
- Much faster training
- See TRAINING_GUIDE.md for details

---

## Next Steps

1. ✅ Complete setup above
2. ✅ Test connection
3. ✅ Start training
4. 📊 Monitor progress
5. 🎮 Evaluate AI performance

Good luck with your training! 🚀
