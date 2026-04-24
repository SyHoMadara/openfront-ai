# Windows Setup Guide (Anaconda + GTX 1050)

Setup guide for Windows with Anaconda and limited internet access.

## Prerequisites

- ✅ Anaconda installed
- ✅ GTX 1050 GPU
- ✅ pip access (local/mirror)
- ✅ Windows 10/11

## Step 1: Check GPU Drivers

Open Command Prompt and run:

```cmd
nvidia-smi
```

You should see your GTX 1050 listed. If not, install NVIDIA drivers first.

## Step 2: Create Conda Environment

Open Anaconda Prompt:

```cmd
cd path\to\openfront
conda create -n openfront python=3.10 -y
conda activate openfront
```

## Step 3: Install PyTorch with CUDA

For GTX 1050, use CUDA 11.8:

```cmd
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

If you have local pip mirror, download these packages:
- torch-2.0.0+cu118
- torchvision-0.15.0+cu118
- torchaudio-2.0.0+cu118

## Step 4: Install Dependencies

```cmd
pip install -r requirements.txt
```

If pip fails, install manually:

```cmd
pip install numpy
pip install gymnasium
pip install stable-baselines3
pip install websocket-client
pip install requests
pip install tensorboard
```

## Step 5: Verify GPU Setup

Create a test file `test_gpu.py`:

```python
import torch
print(f"PyTorch version: {torch.__version__}")
print(f"CUDA available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"CUDA version: {torch.version.cuda}")
    print(f"GPU: {torch.cuda.get_device_name(0)}")
    print(f"GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.2f} GB")
else:
    print("WARNING: CUDA not available, will use CPU")
```

Run it:

```cmd
python test_gpu.py
```

Expected output:
```
PyTorch version: 2.x.x
CUDA available: True
CUDA version: 11.8
GPU: GeForce GTX 1050
GPU Memory: 2.00 GB
```

## Step 6: Configure for Windows

Edit `config.py`:

```python
# Hardware Configuration
HARDWARE_CONFIG = {
    "device": "cuda",  # Use GPU
}

# Checkpoint Configuration (Windows paths)
CHECKPOINT_CONFIG = {
    "save_dir": "./checkpoints",  # Or "C:\\Users\\YourName\\openfront_checkpoints"
    "model_name": "openfront_ppo",
    "save_freq": 10000,
    "keep_last_n": 5,
}
```

## Step 7: Start OpenFront Server

Open a new Command Prompt:

```cmd
cd path\to\OpenFrontIO
npm install
npm run dev
```

Server should start at `http://localhost:8080`

## Step 8: Start Training

In Anaconda Prompt:

```cmd
conda activate openfront
cd path\to\openfront

# Test with simulation first
python main.py --mode train

# Then try online mode
python main.py --mode train --online
```

## Windows Batch Scripts

### train_simulation.bat

```batch
@echo off
call conda activate openfront
python main.py --mode train
pause
```

### train_online.bat

```batch
@echo off
echo Starting OpenFront AI Training (Online Mode)
echo.
echo Make sure OpenFront server is running at localhost:8080
echo.
pause
call conda activate openfront
python main.py --mode train --online
pause
```

### resume_training.bat

```batch
@echo off
call conda activate openfront
python main.py --mode resume --online
pause
```

Save these as `.bat` files and double-click to run!

## Transferring Checkpoints from Google Drive

If you have checkpoints from Colab:

1. Download from Google Drive: `openfront_checkpoints` folder
2. Copy to: `C:\Users\YourName\openfront\checkpoints\`
3. Run: `resume_training.bat`

Or use this Python script `transfer_checkpoints.py`:

```python
import shutil
import os

# Source: Google Drive folder (after downloading)
source = r"C:\Users\YourName\Downloads\openfront_checkpoints"

# Destination: Local checkpoints
dest = r"C:\Users\YourName\openfront\checkpoints"

# Create destination if not exists
os.makedirs(dest, exist_ok=True)

# Copy all .zip files
for file in os.listdir(source):
    if file.endswith('.zip') or file.endswith('.txt'):
        src_file = os.path.join(source, file)
        dst_file = os.path.join(dest, file)
        shutil.copy2(src_file, dst_file)
        print(f"Copied: {file}")

print("\nCheckpoints transferred successfully!")
print(f"Total files: {len(os.listdir(dest))}")
```

Run: `python transfer_checkpoints.py`

## Troubleshooting

### CUDA Not Available

1. Check NVIDIA drivers: `nvidia-smi`
2. Reinstall PyTorch with CUDA:
   ```cmd
   pip uninstall torch torchvision torchaudio
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
   ```

### Out of Memory Error

Reduce batch size in `config.py`:

```python
TRAINING_CONFIG = {
    "batch_size": 16,  # Reduce from 64
    "n_steps": 512,    # Reduce from 2048
}
```

### Server Connection Failed

1. Check server is running: Open browser to `http://localhost:8080`
2. Check Windows Firewall
3. Try simulation mode first: `python main.py --mode train`

### Conda Environment Issues

Reset environment:

```cmd
conda deactivate
conda env remove -n openfront
conda create -n openfront python=3.10 -y
conda activate openfront
pip install -r requirements.txt
```

## Performance Monitoring

### Monitor GPU Usage

In Command Prompt:

```cmd
nvidia-smi -l 1
```

This updates every 1 second. You should see:
- GPU Utilization: 70-95%
- Memory Usage: ~1.5GB / 2GB
- Temperature: <80°C

### Monitor Training Progress

Open another Command Prompt:

```cmd
conda activate openfront
tensorboard --logdir=tensorboard_logs
```

Then open browser: `http://localhost:6006`

## Quick Reference

| Command | Description |
|---------|-------------|
| `conda activate openfront` | Activate environment |
| `python main.py --mode train` | Train (simulation) |
| `python main.py --mode train --online` | Train (online) |
| `python main.py --mode resume --online` | Resume training |
| `nvidia-smi` | Check GPU status |
| `tensorboard --logdir=tensorboard_logs` | View training graphs |

## Expected Performance

With GTX 1050 on Windows:
- **Simulation**: 100-150 steps/sec
- **Online**: 50-80 steps/sec
- **1M steps**: 3-5 hours

Much faster than Colab CPU (30 steps/sec)!

## Next Steps

1. ✅ Verify GPU works: `python test_gpu.py`
2. ✅ Test simulation: `python main.py --mode train`
3. ✅ Start server: `cd OpenFrontIO && npm run dev`
4. ✅ Train online: `python main.py --mode train --online`
5. ✅ Monitor progress: `tensorboard --logdir=tensorboard_logs`
