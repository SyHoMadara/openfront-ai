"""PPO agent for OpenFront training."""

from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import BaseCallback, CheckpointCallback
from stable_baselines3.common.vec_env import DummyVecEnv
import os
import time
from typing import Optional


class TrainingCallback(BaseCallback):
    """
    Custom callback for training monitoring and checkpointing.
    Saves checkpoints frequently for Google Colab compatibility.
    """
    
    def __init__(self, checkpoint_dir: str, checkpoint_interval: int = 120, verbose: int = 1):
        super().__init__(verbose)
        self.checkpoint_dir = checkpoint_dir
        self.checkpoint_interval = checkpoint_interval  # seconds
        self.last_checkpoint_time = time.time()
        self.episode_rewards = []
        self.episode_lengths = []
        
    def _on_step(self) -> bool:
        """Called at each step."""
        # Check if it's time to save checkpoint
        current_time = time.time()
        if current_time - self.last_checkpoint_time >= self.checkpoint_interval:
            self._save_checkpoint()
            self.last_checkpoint_time = current_time
        
        return True
    
    def _on_rollout_end(self) -> None:
        """Called at the end of a rollout."""
        # Log training metrics
        if len(self.model.ep_info_buffer) > 0:
            mean_reward = sum([ep_info["r"] for ep_info in self.model.ep_info_buffer]) / len(self.model.ep_info_buffer)
            mean_length = sum([ep_info["l"] for ep_info in self.model.ep_info_buffer]) / len(self.model.ep_info_buffer)
            
            if self.verbose > 0:
                print(f"Rollout: mean_reward={mean_reward:.2f}, mean_length={mean_length:.2f}")
    
    def _save_checkpoint(self):
        """Save model checkpoint."""
        os.makedirs(self.checkpoint_dir, exist_ok=True)
        
        checkpoint_path = os.path.join(
            self.checkpoint_dir,
            f"checkpoint_{self.num_timesteps}.zip"
        )
        
        self.model.save(checkpoint_path)
        
        if self.verbose > 0:
            print(f"Checkpoint saved: {checkpoint_path}")
        
        # Save training state
        state_path = os.path.join(self.checkpoint_dir, "training_state.txt")
        with open(state_path, "w") as f:
            f.write(f"timesteps: {self.num_timesteps}\n")
            f.write(f"time: {time.time()}\n")


class OpenFrontAgent:
    """
    PPO-based agent for playing OpenFront.
    Optimized for training on limited hardware (Google Colab).
    """
    
    def __init__(self, env, config: dict):
        self.env = env
        self.config = config
        self.model = None
        
    def create_model(self, learning_rate: float = 3e-4, 
                    n_steps: int = 2048, 
                    batch_size: int = 64,
                    device: str = "auto") -> PPO:
        """
        Create PPO model with optimized hyperparameters.
        
        Args:
            learning_rate: Learning rate for optimizer
            n_steps: Number of steps to run for each environment per update
            batch_size: Minibatch size
            device: Device to use ("auto", "cuda", "cpu")
        
        PPO is chosen because:
        - Sample efficient (important for slow game environment)
        - Stable training
        - Works well with discrete and continuous actions
        - Good for partial observability
        """
        
        # Wrap environment
        vec_env = DummyVecEnv([lambda: self.env])
        
        # Create PPO model
        self.model = PPO(
            "MultiInputPolicy",  # For Dict observation space
            vec_env,
            learning_rate=learning_rate,
            n_steps=n_steps,
            batch_size=batch_size,
            n_epochs=10,
            gamma=0.99,  # Discount factor
            gae_lambda=0.95,
            clip_range=0.2,
            ent_coef=0.01,  # Entropy coefficient for exploration
            vf_coef=0.5,
            max_grad_norm=0.5,
            device=device,  # GPU/CPU selection
            verbose=1,
            tensorboard_log="./tensorboard_logs/",
        )
        
        return self.model
    
    def train(self, total_timesteps: int, checkpoint_dir: str = "./checkpoints"):
        """
        Train the agent.
        
        Args:
            total_timesteps: Total number of timesteps to train
            checkpoint_dir: Directory to save checkpoints
        """
        if self.model is None:
            raise ValueError("Model not created. Call create_model() first.")
        
        # Create callback for checkpointing
        callback = TrainingCallback(
            checkpoint_dir=checkpoint_dir,
            checkpoint_interval=self.config.get("checkpoint_interval_seconds", 120)
        )
        
        # Train
        print(f"Starting training for {total_timesteps} timesteps...")
        self.model.learn(
            total_timesteps=total_timesteps,
            callback=callback,
            progress_bar=True
        )
        
        print("Training completed!")
        
        # Save final model
        final_path = os.path.join(checkpoint_dir, "final_model.zip")
        self.model.save(final_path)
        print(f"Final model saved: {final_path}")
    
    def load(self, model_path: str):
        """Load a trained model."""
        self.model = PPO.load(model_path, env=self.env)
        print(f"Model loaded from: {model_path}")
    
    def predict(self, observation, deterministic: bool = False):
        """Predict action for given observation."""
        if self.model is None:
            raise ValueError("Model not loaded or created.")
        
        action, _states = self.model.predict(observation, deterministic=deterministic)
        return action
    
    def evaluate(self, n_episodes: int = 10):
        """Evaluate the agent."""
        if self.model is None:
            raise ValueError("Model not loaded or created.")
        
        episode_rewards = []
        episode_lengths = []
        
        for episode in range(n_episodes):
            obs, info = self.env.reset()
            done = False
            episode_reward = 0
            episode_length = 0
            
            while not done:
                action = self.predict(obs, deterministic=True)
                obs, reward, terminated, truncated, info = self.env.step(action)
                done = terminated or truncated
                
                episode_reward += reward
                episode_length += 1
            
            episode_rewards.append(episode_reward)
            episode_lengths.append(episode_length)
            
            print(f"Episode {episode + 1}: reward={episode_reward:.2f}, length={episode_length}")
        
        mean_reward = sum(episode_rewards) / len(episode_rewards)
        mean_length = sum(episode_lengths) / len(episode_lengths)
        
        print(f"\nEvaluation over {n_episodes} episodes:")
        print(f"Mean reward: {mean_reward:.2f}")
        print(f"Mean length: {mean_length:.2f}")
        
        return mean_reward, mean_length
