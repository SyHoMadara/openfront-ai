# Quick Start Guide

## 5-Minute Setup

### Option 1: Google Colab (Recommended)

1. **Open Colab Notebook**
   - Upload `colab_training.ipynb` to Google Colab
   - Or open directly: [Open in Colab](https://colab.research.google.com)

2. **Run Setup Cells**
   ```python
   # Cell 1: Mount Drive
   # Cell 2: Clone repo
   # Cell 3: Install dependencies
   ```

3. **Start Training**
   ```python
   # Cell 4: Configure checkpoints
   # Cell 5: Start training
   ```

4. **Keep Running**
   - Run training cell repeatedly
   - Each session continues from last checkpoint
   - Checkpoints save every 2 minutes

### Option 2: Local PC

1. **Clone Repository**
   ```bash
   cd openfront
   ```

2. **Setup Virtual Environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start Training**
   ```bash
   python main.py --mode train
   ```

## Configuration

Edit `config.py` to customize:

```python
# Change map
GAME_CONFIG["gameMap"] = "Tribes"  # or "Nashan"

# Adjust training time
TRAINING_CONFIG["max_episode_ticks"] = 600  # 5 minutes

# Change difficulty
GAME_CONFIG["difficulty"] = "Impossible"
```

## Monitor Progress

### TensorBoard
```bash
tensorboard --logdir=./tensorboard_logs
```

### Check Checkpoints
```bash
ls -lh checkpoints/
```

### View Training State
```bash
cat checkpoints/training_state.txt
```

## Resume Training

```bash
python main.py --mode resume
```

## Evaluate Model

```bash
python main.py --mode evaluate
```

## Troubleshooting

### Training too slow?
- Reduce `max_episode_ticks` to 300 (2.5 minutes)
- Reduce `n_steps` to 1024
- Use smaller batch_size (32)

### Out of memory?
- Reduce `batch_size` to 32
- Reduce `n_steps` to 1024
- Close other applications

### Agent not learning?
- Check reward function in `environment/game_env.py`
- Verify game state is updating
- Monitor TensorBoard for metrics

## Expected Timeline

- **Hour 1**: Setup complete, first training runs
- **Day 1**: Agent learns to spawn and survive
- **Week 1**: Basic expansion strategies
- **Week 2**: Competent gameplay
- **Month 1**: Strong strategic play

## Next Steps

1. Read `TRAINING_GUIDE.md` for detailed explanation
2. Read `RECOMMENDATIONS.md` for best practices
3. Adjust `config.py` based on your needs
4. Start training and monitor progress

Good luck! 🎮🤖
