# Simple Start Guide (Low Bandwidth Friendly!)

## 🎉 Good News!

- ✅ No local server needed
- ✅ No ngrok needed
- ✅ No authentication needed
- ✅ Works with slow internet
- ✅ Just use Google Colab!

## 3 Steps to Start Training

### Step 1: Open Google Colab

Go to: https://colab.research.google.com

### Step 2: Copy-Paste This Code

Create a new notebook and paste these cells:

**Cell 1: Setup**
```python
# Mount Drive
from google.colab import drive
drive.mount('/content/drive')

# Clone repo (replace with your GitHub URL)
!git clone https://github.com/YOUR_USERNAME/openfront-ai.git
%cd openfront-ai/openfront

# Install
!pip install -q -r requirements.txt

print("✅ Setup complete!")
```

**Cell 2: Test Connection**
```python
# Test connection to openfront.io
!python test_connection.py
```

If you see "✅ Connection test PASSED", continue!

**Cell 3: Start Training**
```python
# Train (run this cell repeatedly every 20 minutes)
!python main.py --mode resume
```

### Step 3: Keep Training

Every 20 minutes:
1. Re-run Cell 3
2. Training continues from last checkpoint
3. Progress auto-saves to Google Drive

That's it! 🚀

---

## What's Happening?

Your AI is:
1. Connecting to openfront.io (as guest, no login!)
2. Creating private solo games
3. Playing against AI nations (Impossible difficulty)
4. Learning from experience
5. Getting better over time

---

## Check Progress

**Cell 4: View Progress**
```python
import os

checkpoint_dir = '/content/drive/MyDrive/openfront_checkpoints'
checkpoints = [f for f in os.listdir(checkpoint_dir) if f.endswith('.zip')]

print(f"Training sessions: {len(checkpoints)}")
if checkpoints:
    latest = max(checkpoints)
    steps = latest.replace('checkpoint_', '').replace('.zip', '')
    print(f"Total steps: {steps}")
```

---

## Expected Timeline

| Time | What to Expect |
|------|----------------|
| Day 1 | AI learns to spawn and survive |
| Week 1 | AI expands territory |
| Week 2 | AI fights strategically |
| Month 1 | AI plays competently |

---

## Your Network Usage

- Opening Colab: ~1 MB
- Running cells: ~10 KB each
- Checking progress: ~50 KB

**Total: ~2 MB/hour from YOUR network**

Colab does the heavy work with its fast connection!

---

## Troubleshooting

### ❌ "Connection failed"

**Try:**
```python
# In a new cell
import config
config.SERVER_CONFIG['connection_timeout'] = 60
!python test_connection.py
```

### ❌ "Module not found"

**Try:**
```python
!pip install -q --upgrade -r requirements.txt
```

### ❌ "Checkpoint not found"

**Try:**
```python
# First time? Use train instead of resume
!python main.py --mode train
```

---

## Tips

1. **Run Cell 3 every 20 minutes** - Keeps training going
2. **Don't close Colab tab** - Or training stops
3. **Check progress daily** - See how AI improves
4. **Be patient** - Learning takes time!

---

## Questions?

**Q: Do I need to keep my PC on?**
A: No! Everything runs on Colab.

**Q: Will this use my internet?**
A: Very little (~2 MB/hour). Colab does the heavy work.

**Q: How long until AI is good?**
A: Basic play: 1 week. Good play: 1 month.

**Q: Can I stop and resume later?**
A: Yes! Checkpoints save to Drive automatically.

**Q: Does this bother other players?**
A: No! Your AI plays private solo games.

---

## That's It!

Just run Cell 3 repeatedly and watch your AI learn! 🎮🤖

For more details, see:
- LOW_BANDWIDTH_GUIDE.md
- TRAINING_GUIDE.md
- CONNECTION_GUIDE.md
