# Connecting to OpenFront from Google Colab

## Two Approaches

### Approach 1: Local Game Server + Ngrok Tunnel (Development)
**Best for**: Testing, debugging, development
**Pros**: Full control, can modify game, free
**Cons**: Requires your PC to be on, setup complexity

### Approach 2: Official OpenFront Server (Production)
**Best for**: Real training, production use
**Pros**: Always available, no setup, real game environment
**Cons**: Need to handle authentication, rate limits

---

## Approach 1: Local Server + Ngrok (Recommended for Start)

### Step 1: Run OpenFront Server Locally

On your local PC:

```bash
# Navigate to OpenFrontIO directory
cd OpenFrontIO

# Install dependencies (first time only)
npm run inst

# Start the development server
npm run dev
```

This starts:
- Game server on `ws://localhost:8080`
- Web client on `http://localhost:3000`

### Step 2: Expose Server with Ngrok

Ngrok creates a public URL that tunnels to your local server.

**Install Ngrok:**
```bash
# Download from https://ngrok.com/download
# Or use package manager:
# Mac: brew install ngrok
# Linux: snap install ngrok
```

**Create Tunnel:**
```bash
# Expose port 8080 (game server)
ngrok http 8080
```

You'll see output like:
```
Forwarding  https://abc123.ngrok.io -> http://localhost:8080
```

**Copy the HTTPS URL** (e.g., `wss://abc123.ngrok.io`)

### Step 3: Configure Colab to Use Ngrok URL

In your Colab notebook:

```python
# Set the ngrok URL
import os
os.environ['GAME_SERVER_URL'] = 'wss://abc123.ngrok.io'

# Update config
import config
config.SERVER_CONFIG['url'] = 'wss://abc123.ngrok.io'
```

### Step 4: Start Training

```python
!python main.py --mode train
```

---

## Approach 2: Official OpenFront Server

### Step 1: Understand Authentication

OpenFront uses token-based authentication. You need:
1. A valid token (JWT or UUID)
2. Turnstile token (for bot protection)

**For Development/Testing:**
- Use a development token
- Or create a guest account

### Step 2: Configure for Production Server

```python
# In Colab
import config

config.SERVER_CONFIG['url'] = 'wss://api.openfront.io'
config.SERVER_CONFIG['username'] = 'AI_Agent_YourName'
config.SERVER_CONFIG['token'] = 'your-token-here'  # Get from OpenFront
```

### Step 3: Handle Rate Limits

The official server has rate limits. Add delays:

```python
import time

# In your training loop
time.sleep(1)  # Wait between games
```

---

## Approach 3: Hybrid (Best for Serious Training)

### Use Simulation Mode

Instead of connecting to a real server, simulate the game locally:

**Advantages:**
- No network latency
- No rate limits
- Faster training
- Full control

**Implementation:**
1. Extract game logic from OpenFrontIO
2. Run game simulation in Python
3. Train against simulated environment

This is more complex but gives best results.

---

## Quick Start: Local + Ngrok (Easiest)

### On Your PC:

**Terminal 1 - Game Server:**
```bash
cd OpenFrontIO
npm run dev
```

**Terminal 2 - Ngrok:**
```bash
ngrok http 8080
```

Copy the ngrok URL (e.g., `wss://abc123.ngrok.io`)

### In Google Colab:

```python
# Cell 1: Setup
from google.colab import drive
drive.mount('/content/drive')

!git clone https://github.com/YOUR_USERNAME/openfront-ai.git
%cd openfront-ai/openfront
!pip install -q -r requirements.txt

# Cell 2: Configure Connection
import config
config.SERVER_CONFIG['url'] = 'wss://YOUR_NGROK_URL_HERE.ngrok.io'
config.CHECKPOINT_CONFIG['save_dir'] = '/content/drive/MyDrive/openfront_checkpoints'

# Cell 3: Test Connection
from environment import GameClient
client = GameClient(
    server_url=config.SERVER_CONFIG['url'],
    username='AI_Test'
)
connected = client.connect(config.GAME_CONFIG)
print(f"Connected: {connected}")

# Cell 4: Start Training
!python main.py --mode train
```

---

## Troubleshooting

### Issue: Can't connect to local server
**Solution:**
- Check server is running (`npm run dev`)
- Check ngrok is running
- Verify ngrok URL is correct
- Use `wss://` not `ws://` for ngrok

### Issue: Connection timeout
**Solution:**
- Check firewall settings
- Verify ngrok tunnel is active
- Try restarting ngrok

### Issue: Authentication failed
**Solution:**
- For local server: Use development mode (no auth needed)
- For official server: Get valid token

### Issue: Game not starting
**Solution:**
- Check game configuration is valid
- Verify map name is correct
- Check nations/tribes settings

---

## Alternative: Offline Training (Advanced)

For best performance, implement offline training:

1. **Extract Game Engine:**
   - Copy game logic from OpenFrontIO
   - Implement in Python
   - No network needed

2. **Simulate Games:**
   - Run game simulation locally
   - Much faster than real-time
   - No connection issues

3. **Train Offline:**
   - Train against simulated environment
   - 10-100x faster than real-time
   - Test on real server periodically

This requires more setup but gives best results.

---

## Recommended Workflow

### Phase 1: Development (Local + Ngrok)
- Test connection
- Debug environment
- Verify training loop
- Quick iterations

### Phase 2: Initial Training (Local + Ngrok)
- First 50k-100k steps
- Verify AI learns
- Tune hyperparameters
- Monitor progress

### Phase 3: Serious Training (Offline Simulation)
- Implement game simulation
- Train offline for speed
- 500k-1M+ steps
- Periodic real-game testing

### Phase 4: Evaluation (Official Server)
- Test trained AI
- Play real games
- Measure performance
- Compare to humans

---

## Security Notes

### Local Server
- Only expose via ngrok when training
- Don't share ngrok URL publicly
- Stop ngrok when done

### Official Server
- Don't share your token
- Respect rate limits
- Follow terms of service
- Don't spam games

---

## Cost Comparison

| Method | Cost | Speed | Reliability |
|--------|------|-------|-------------|
| Local + Ngrok | Free | Medium | Depends on PC |
| Official Server | Free* | Slow | High |
| Offline Sim | Free | Fast | High |

*Official server is free but may have rate limits

---

## Next Steps

1. **Choose your approach** (recommend Local + Ngrok for start)
2. **Set up connection** (follow steps above)
3. **Test connection** (verify it works)
4. **Start training** (run training script)
5. **Monitor progress** (check TensorBoard)

Need help? Check the troubleshooting section or ask for assistance!
