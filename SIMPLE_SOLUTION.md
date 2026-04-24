# Simple Solution: Use Local Server

## The Problem

Connecting to openfront.io requires:
1. Creating a game via REST API first
2. Getting the worker ID for that game
3. Connecting WebSocket to the correct worker path
4. Complex authentication flow

This is too complicated for initial training.

## The Solution: Run Local Server

**Much simpler approach:**

### On Your PC:

```bash
cd OpenFrontIO
npm run dev
```

This starts a local game server on `localhost:8080`.

### In Google Colab:

Use ngrok to expose your local server:

```bash
# On your PC (separate terminal)
ngrok http 8080
```

Copy the ngrok URL (e.g., `https://abc123.ngrok-free.app`)

### Update Config in Colab:

```python
import config
config.SERVER_CONFIG['url'] = 'wss://abc123.ngrok-free.app'  # Your ngrok URL
```

### Then Train:

```python
!python main.py --mode train
```

## Why This Works

- Local server has no authentication
- Direct WebSocket connection
- Full control over game settings
- Works with your slow internet (ngrok handles it)

## Alternative: Simulation Mode (Coming Soon)

We're working on a simulation mode that runs the game logic locally in Python, no server needed. This will be:
- Faster (no network)
- More reliable
- Better for training

For now, use the local server + ngrok approach above.

## Summary

1. Run `npm run dev` in OpenFrontIO
2. Run `ngrok http 8080` 
3. Copy ngrok URL to Colab config
4. Start training

That's it! 🚀
