# Using Browser Authentication for OpenFront AI Training

Since you have unstable internet and can't use ngrok, the best approach is to use your browser's authentication directly.

## Quick Steps

### 1. Get Your Player ID from Browser

1. Open https://openfront.io in your browser
2. Press F12 (or Right-click → Inspect)
3. Go to **Console** tab
4. Paste this and press Enter:

```javascript
localStorage.getItem('player_persistent_id')
```

5. Copy the UUID that appears (looks like: `"550e8400-e29b-41d4-a716-446655440000"`)

### 2. Update Config in Colab

```python
import config

# Paste your UUID here (remove the quotes)
config.SERVER_CONFIG['player_id'] = '550e8400-e29b-41d4-a716-446655440000'

# Update URL
config.SERVER_CONFIG['url'] = 'wss://api.openfront.io'
```

### 3. Test Connection

```python
!python test_connection.py
```

## Alternative: Use Simulation Mode (Recommended!)

Since your internet is unstable, **simulation mode is better**:

```python
# In config.py, it's already set to:
SERVER_CONFIG = {
    "mode": "simulation",  # No internet needed!
}
```

### Benefits of Simulation Mode:

✅ **No internet needed** - Works completely offline  
✅ **Much faster** - No network latency  
✅ **More reliable** - No disconnections  
✅ **Works on Colab** - No setup required  
✅ **Better for training** - 10-100x faster iterations  

### How to Use Simulation Mode:

Just run:

```python
!python main.py --mode train
```

That's it! The AI will train using a local simulation of the game.

## Which Should You Choose?

| Method | Internet Needed | Speed | Reliability | Setup |
|--------|----------------|-------|-------------|-------|
| **Simulation** | ❌ No | ⚡ Very Fast | ✅ Perfect | ✅ None |
| Browser Auth | ✅ Yes (stable) | 🐌 Slow | ⚠️ Depends | 🔧 Medium |
| Local Server | ✅ Yes (ngrok) | 🐌 Slow | ❌ Poor | 🔧 Complex |

**Recommendation: Use Simulation Mode!**

Your unstable internet makes simulation mode the perfect choice. It's:
- Faster
- More reliable  
- Easier to use
- No setup needed

## Start Training Now

```python
# In Colab
%cd openfront
!python main.py --mode train
```

The AI will start learning immediately, no internet connection required! 🚀
