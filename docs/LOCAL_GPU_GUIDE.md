# Local GPU Training Guide (GTX 1050)

This guide explains how to train the OpenFront AI on your local laptop with GTX 1050 GPU.

## Prerequisites

1. **NVIDIA GPU Drivers**: Make sure you have the latest NVIDIA drivers installed
2. **CUDA Toolkit**: Install CUDA 11.8 or 12.x
3. **Python 3.8+**: Python environment
4. **OpenFront Server**: Local server running at localhost:8080

## Setup Steps

### 1. Install CUDA and PyTorch

```bash
# Check if CUDA is available
nvidia-smi

# Install PyTorch with CUDA support
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### 2. Install Dependencies

```bash
cd openfront
pip install -r requirements.txt
```

### 3. Start Local OpenFront Server

In a separate terminal:

```bash
cd OpenFrontIO
npm install  # First time only
npm run dev
```

The server should start at `http://localhost:8080`

### 4. Configure for GPU Training

Edit `config.py`:

```python
# Hardware Configuration
HARDWARE_CONFIG = {
    "device": "cuda",  # Force GPU usage
}

# Checkpoint Configuration (local)
CHECKPOINT_CONFIG = {
    "save_dir": "./checkpoints",  # Local directory
    "model_name": "openfront_ppo",
    "save_freq": 10000,
    "keep_last_n": 5,
}
```

## Training Modes

### Simulation Mode (Testing)

Fast local training without server connection:

```bash
python main.py --mode train
```

### Online Mode (Real Training)

Connect to local OpenFront server:

```bash
python main.py --mode train --online
```

### Resume Training

Continue from last checkpoint:

```bash
python main.py --mode resume --online
```

## GPU Performance Tips

### 1. Optimize Batch Size

For GTX 1050 (2GB VRAM), use smaller batches:

```python
TRAINING_CONFIG = {
    "batch_size": 32,  # Reduce if out of memory
    "n_steps": 1024,   # Reduce if needed
}
```

### 2. Monitor GPU Usage

```bash
# In another terminal
watch -n 1 nvidia-smi
```

You should see:
- GPU utilization: 70-95%
- Memory usage: ~1.5-1.8GB
- Temperature: <80°C

### 3. CPU vs GPU Performance

| Device | Steps/sec | Training Time (1M steps) |
|--------|-----------|--------------------------|
| CPU    | ~30       | ~9 hours                 |
| GPU    | ~100-150  | ~2-3 hours               |

## Troubleshooting

### CUDA Out of Memory

Reduce batch size and n_steps:

```python
TRAINING_CONFIG = {
    "batch_size": 16,   # Smaller batch
    "n_steps": 512,     # Fewer steps
}
```

### GPU Not Detected

Check PyTorch CUDA:

```python
import torch
print(torch.cuda.is_available())  # Should be True
print(torch.cuda.get_device_name(0))  # Should show GTX 1050
```

### Server Connection Failed

1. Check server is running: `curl http://localhost:8080`
2. Check firewall settings
3. Try simulation mode first to verify training works

### Slow Training

If GPU training is slower than expected:
1. Check GPU utilization with `nvidia-smi`
2. Close other GPU applications
3. Update NVIDIA drivers
4. Verify CUDA version matches PyTorch

## Expected Results

### Simulation Mode
- Very fast (150+ steps/sec)
- But too simple - AI learns in ~20k steps
- Good for testing code changes

### Online Mode
- Slower (50-100 steps/sec with GPU)
- Real game complexity
- Needs 500k-1M steps to learn well

## Checkpoints

Checkpoints save every 2 minutes to `./checkpoints/`:
- `checkpoint_XXXX.zip` - Model weights
- `training_state.txt` - Training progress

To resume training, just run:
```bash
python main.py --mode resume --online
```

## Next Steps

1. Start with simulation mode to verify GPU works
2. Switch to online mode for real training
3. Monitor progress with TensorBoard:
   ```bash
   tensorboard --logdir=./tensorboard_logs
   ```
4. Train for at least 500k steps
5. Evaluate the trained model

## Performance Comparison

### Your Setup (GTX 1050 + Good CPU)
- **Simulation**: 150+ steps/sec
- **Online**: 50-100 steps/sec
- **1M steps**: ~3-5 hours

### Google Colab (CPU only)
- **Simulation**: 30 steps/sec
- **Online**: Not reliable (unstable internet)
- **1M steps**: ~9 hours

**Recommendation**: Use local GPU for online training, it's 3x faster and more reliable!
