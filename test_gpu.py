"""Test GPU availability and configuration."""

import torch

print("=" * 50)
print("GPU Configuration Test")
print("=" * 50)
print()

print(f"PyTorch version: {torch.__version__}")
print(f"CUDA available: {torch.cuda.is_available()}")
print()

if torch.cuda.is_available():
    print(f"CUDA version: {torch.version.cuda}")
    print(f"GPU Device: {torch.cuda.get_device_name(0)}")
    print(f"GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.2f} GB")
    print()
    
    # Test GPU computation
    print("Testing GPU computation...")
    x = torch.randn(1000, 1000).cuda()
    y = torch.randn(1000, 1000).cuda()
    z = torch.matmul(x, y)
    print("✅ GPU computation successful!")
    print()
    
    print("=" * 50)
    print("✅ GPU is ready for training!")
    print("=" * 50)
else:
    print("⚠️  WARNING: CUDA not available")
    print("Training will use CPU (slower)")
    print()
    print("To fix:")
    print("1. Install NVIDIA drivers")
    print("2. Install PyTorch with CUDA:")
    print("   pip install torch --index-url https://download.pytorch.org/whl/cu118")
    print()
    print("=" * 50)
