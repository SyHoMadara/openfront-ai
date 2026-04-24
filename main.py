"""
Main training script for OpenFront AI.

Usage:
    python main.py --mode train          # Train new model
    python main.py --mode resume         # Resume from checkpoint
    python main.py --mode evaluate       # Evaluate trained model
"""

import argparse
import os
from config import GAME_CONFIG, TRAINING_CONFIG, CHECKPOINT_CONFIG
from environment import OpenFrontEnv
from agent import OpenFrontAgent


def train_new_model():
    """Train a new model from scratch."""
    print("=" * 50)
    print("Training New OpenFront AI Model")
    print("=" * 50)
    print(f"Map: {GAME_CONFIG['gameMap']}")
    print(f"Difficulty: {GAME_CONFIG['difficulty']}")
    print(f"Max episode ticks: {TRAINING_CONFIG['max_episode_ticks']}")
    print(f"Total timesteps: {TRAINING_CONFIG['total_timesteps']}")
    print("=" * 50)
    
    # Create environment
    env = OpenFrontEnv(
        game_config=GAME_CONFIG,
        max_ticks=TRAINING_CONFIG["max_episode_ticks"]
    )
    
    # Create agent
    agent = OpenFrontAgent(env, TRAINING_CONFIG)
    agent.create_model(
        learning_rate=TRAINING_CONFIG["learning_rate"],
        n_steps=TRAINING_CONFIG["n_steps"],
        batch_size=TRAINING_CONFIG["batch_size"]
    )
    
    # Train
    agent.train(
        total_timesteps=TRAINING_CONFIG["total_timesteps"],
        checkpoint_dir=CHECKPOINT_CONFIG["save_dir"]
    )
    
    print("\nTraining completed successfully!")


def resume_training():
    """Resume training from latest checkpoint."""
    checkpoint_dir = CHECKPOINT_CONFIG["save_dir"]
    
    # Find latest checkpoint
    if not os.path.exists(checkpoint_dir):
        print(f"No checkpoint directory found at {checkpoint_dir}")
        print("Starting new training instead...")
        train_new_model()
        return
    
    checkpoints = [f for f in os.listdir(checkpoint_dir) if f.endswith(".zip")]
    if not checkpoints:
        print("No checkpoints found. Starting new training...")
        train_new_model()
        return
    
    # Get latest checkpoint
    latest_checkpoint = max(checkpoints, key=lambda x: os.path.getctime(os.path.join(checkpoint_dir, x)))
    checkpoint_path = os.path.join(checkpoint_dir, latest_checkpoint)
    
    print("=" * 50)
    print("Resuming Training from Checkpoint")
    print("=" * 50)
    print(f"Loading: {checkpoint_path}")
    print("=" * 50)
    
    # Create environment
    env = OpenFrontEnv(
        game_config=GAME_CONFIG,
        max_ticks=TRAINING_CONFIG["max_episode_ticks"]
    )
    
    # Create agent and load checkpoint
    agent = OpenFrontAgent(env, TRAINING_CONFIG)
    agent.load(checkpoint_path)
    
    # Continue training
    agent.train(
        total_timesteps=TRAINING_CONFIG["total_timesteps"],
        checkpoint_dir=checkpoint_dir
    )
    
    print("\nTraining completed successfully!")


def evaluate_model():
    """Evaluate a trained model."""
    checkpoint_dir = CHECKPOINT_CONFIG["save_dir"]
    model_path = os.path.join(checkpoint_dir, "final_model.zip")
    
    if not os.path.exists(model_path):
        print(f"No trained model found at {model_path}")
        return
    
    print("=" * 50)
    print("Evaluating Trained Model")
    print("=" * 50)
    print(f"Model: {model_path}")
    print("=" * 50)
    
    # Create environment
    env = OpenFrontEnv(
        game_config=GAME_CONFIG,
        max_ticks=TRAINING_CONFIG["max_episode_ticks"]
    )
    
    # Create agent and load model
    agent = OpenFrontAgent(env, TRAINING_CONFIG)
    agent.load(model_path)
    
    # Evaluate
    agent.evaluate(n_episodes=10)


def main():
    parser = argparse.ArgumentParser(description="OpenFront AI Training")
    parser.add_argument(
        "--mode",
        type=str,
        choices=["train", "resume", "evaluate"],
        default="train",
        help="Mode: train (new), resume (from checkpoint), or evaluate"
    )
    
    args = parser.parse_args()
    
    if args.mode == "train":
        train_new_model()
    elif args.mode == "resume":
        resume_training()
    elif args.mode == "evaluate":
        evaluate_model()


if __name__ == "__main__":
    main()
