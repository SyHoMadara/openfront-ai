"""Transfer checkpoints from Google Drive download to local directory."""

import shutil
import os
import sys

def transfer_checkpoints(source_dir, dest_dir="./checkpoints"):
    """
    Transfer checkpoint files from source to destination.
    
    Args:
        source_dir: Path to downloaded checkpoints (from Google Drive)
        dest_dir: Destination directory (default: ./checkpoints)
    """
    
    # Check source exists
    if not os.path.exists(source_dir):
        print(f"❌ Source directory not found: {source_dir}")
        print("\nPlease download checkpoints from Google Drive first!")
        return False
    
    # Create destination
    os.makedirs(dest_dir, exist_ok=True)
    
    # Find checkpoint files
    checkpoint_files = []
    for file in os.listdir(source_dir):
        if file.endswith('.zip') or file == 'training_state.txt':
            checkpoint_files.append(file)
    
    if not checkpoint_files:
        print(f"❌ No checkpoint files found in: {source_dir}")
        return False
    
    print("=" * 50)
    print("Transferring Checkpoints")
    print("=" * 50)
    print(f"Source: {source_dir}")
    print(f"Destination: {dest_dir}")
    print(f"Files to transfer: {len(checkpoint_files)}")
    print()
    
    # Copy files
    transferred = 0
    for file in checkpoint_files:
        src_file = os.path.join(source_dir, file)
        dst_file = os.path.join(dest_dir, file)
        
        try:
            shutil.copy2(src_file, dst_file)
            print(f"✅ {file}")
            transferred += 1
        except Exception as e:
            print(f"❌ {file} - Error: {e}")
    
    print()
    print("=" * 50)
    print(f"✅ Transfer complete!")
    print(f"Transferred: {transferred}/{len(checkpoint_files)} files")
    print("=" * 50)
    print()
    print("To resume training:")
    print("  python main.py --mode resume --online")
    print()
    
    return True


if __name__ == "__main__":
    print()
    print("=" * 50)
    print("Checkpoint Transfer Tool")
    print("=" * 50)
    print()
    
    # Get source directory
    if len(sys.argv) > 1:
        source = sys.argv[1]
    else:
        print("Enter the path to your downloaded checkpoints folder:")
        print("(e.g., C:\\Users\\YourName\\Downloads\\openfront_checkpoints)")
        print()
        source = input("Source path: ").strip().strip('"')
    
    # Get destination (optional)
    if len(sys.argv) > 2:
        dest = sys.argv[2]
    else:
        dest = "./checkpoints"
    
    print()
    transfer_checkpoints(source, dest)
