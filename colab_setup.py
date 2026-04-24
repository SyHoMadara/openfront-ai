"""
Google Colab Setup Script for OpenFront AI Training

Run this in Colab to set up everything needed for training.
"""

def setup_colab():
    """Complete setup for Colab environment."""
    
    print("=" * 60)
    print("OpenFront AI - Google Colab Setup")
    print("=" * 60)
    
    # Step 1: Mount Google Drive
    print("\n[1/6] Mounting Google Drive...")
    try:
        from google.colab import drive
        drive.mount('/content/drive')
        print("✅ Google Drive mounted")
    except Exception as e:
        print(f"⚠️  Not running in Colab or Drive mount failed: {e}")
    
    # Step 2: Clone repository (if not exists)
    print("\n[2/6] Setting up repository...")
    import os
    if not os.path.exists('openfront'):
        print("Cloning repository...")
        # User needs to replace with their repo URL
        print("⚠️  Please clone your repository manually:")
        print("!git clone https://github.com/YOUR_USERNAME/openfront-ai.git")
        print("Then run: %cd openfront-ai/openfront")
    else:
        print("✅ Repository already exists")
        os.chdir('openfront')
    
    # Step 3: Install dependencies
    print("\n[3/6] Installing dependencies...")
    import subprocess
    try:
        subprocess.run(['pip', 'install', '-q', '-r', 'requirements.txt'], check=True)
        print("✅ Dependencies installed")
    except Exception as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False
    
    # Step 4: Configure checkpoint directory
    print("\n[4/6] Configuring checkpoint directory...")
    checkpoint_dir = '/content/drive/MyDrive/openfront_checkpoints'
    os.makedirs(checkpoint_dir, exist_ok=True)
    
    # Update config
    import config
    config.CHECKPOINT_CONFIG['save_dir'] = checkpoint_dir
    print(f"✅ Checkpoints will save to: {checkpoint_dir}")
    
    # Step 5: Configure game server connection
    print("\n[5/6] Configuring game server connection...")
    print("\nYou have two options:")
    print("A) Local server + Ngrok (recommended for development)")
    print("B) Official OpenFront server (for production)")
    print("\nFor option A:")
    print("  1. Run 'npm run dev' in OpenFrontIO directory on your PC")
    print("  2. Run 'ngrok http 8080' to create tunnel")
    print("  3. Copy the ngrok URL (e.g., wss://abc123.ngrok.io)")
    print("  4. Set it below")
    print("\nFor option B:")
    print("  Use: wss://api.openfront.io")
    
    server_url = input("\nEnter game server URL (or press Enter for default): ").strip()
    if server_url:
        config.SERVER_CONFIG['url'] = server_url
        print(f"✅ Server URL set to: {server_url}")
    else:
        print(f"ℹ️  Using default: {config.SERVER_CONFIG['url']}")
    
    # Step 6: Test connection
    print("\n[6/6] Testing connection...")
    print("Run: !python test_connection.py")
    
    print("\n" + "=" * 60)
    print("Setup Complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Test connection: !python test_connection.py")
    print("2. Start training: !python main.py --mode train")
    print("3. Monitor progress: Check TensorBoard")
    print("\nFor detailed instructions, see CONNECTION_GUIDE.md")
    
    return True


if __name__ == "__main__":
    setup_colab()
