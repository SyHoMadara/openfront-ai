# OpenFront Game Mechanics Explained

## Understanding Difficulty, Nations, and Tribes

### Difficulty Setting
**Controls**: How intelligent the AI nations play

| Difficulty | AI Behavior |
|------------|-------------|
| Easy | Passive, makes mistakes, poor timing |
| Medium | Moderate strategy, some mistakes |
| Hard | Good strategy, aggressive, few mistakes |
| **Impossible** | **Optimal strategy, perfect timing, no mistakes** |

**For Training**: Use Impossible
- Forces your AI to learn optimal play
- No bad habits from exploiting weak opponents
- Skills transfer down to easier difficulties

### Nations (AI Players)
**What they are**: Computer-controlled players with full AI

**Characteristics**:
- Have their own territory
- Collect gold and troops
- Build structures (cities, factories, defenses)
- Attack other players
- Form alliances (if enabled)
- Use strategy based on difficulty setting

**On Australia Map**:
- Default: 61 nations
- Can be set to: "default", "disabled", or 1-400
- Recommended: Keep at "default" (61)

### Tribes (Neutral Territories)
**What they are**: Small neutral territories without AI

**Characteristics**:
- No active AI control
- Just territory to capture
- Provide early expansion opportunities
- Don't attack or defend actively
- Easy to conquer

**Configuration**:
- Can be set 0-400
- Default varies by map
- More tribes = more early expansion options

## Map Comparison

### Australia (Recommended)
- **Size**: Medium (~400x300 tiles)
- **Nations**: 61 default
- **Geography**: Coastal, inland, islands
- **Difficulty**: Moderate complexity
- **Training time**: Medium
- **Why good**: Balanced, strategic depth, not too complex

### Tribes (Small Map)
- **Size**: Small (~200x200 tiles)
- **Nations**: Fewer (varies)
- **Geography**: Simple
- **Difficulty**: Low complexity
- **Training time**: Fast
- **Why good**: Quick iterations, simple strategies

### Nashan (Small Map)
- **Size**: Small
- **Nations**: Fewer
- **Geography**: Simple
- **Difficulty**: Low complexity
- **Training time**: Fast
- **Why good**: Quick iterations

### World (Large Map)
- **Size**: Very large (~1000x500 tiles)
- **Nations**: Many (100+)
- **Geography**: Complex, all continents
- **Difficulty**: High complexity
- **Training time**: Very slow
- **Why avoid initially**: Too complex, slow training

## Recommended Configuration for Training

```python
GAME_CONFIG = {
    # Map selection
    "gameMap": "Australia",  # Good balance
    
    # AI intelligence
    "difficulty": "Impossible",  # Smartest AI
    
    # Balanced 50/50 split
    "nations": 50,  # AI opponents (smart, challenging)
    # Tribes: ~50 (configured in game UI/API)
    # Total: ~100 opponents
    
    # Game mode
    "gameMode": "Free For All",  # Everyone vs everyone
    
    # Disable alliances
    "disableAlliances": True,  # Simplifies learning
}
```

## Why 50 Nations + 50 Tribes?

### Perfect Balance for Learning

**Too Many Nations (e.g., 100 nations, 0 tribes)**
- ❌ Too hard - all opponents are smart
- ❌ No easy expansion opportunities
- ❌ AI gets overwhelmed early
- ❌ Slow learning progress

**Too Many Tribes (e.g., 0 nations, 100 tribes)**
- ❌ Too easy - no real challenge
- ❌ AI learns bad habits
- ❌ Doesn't prepare for real games
- ❌ Strategies don't transfer

**50/50 Split (50 nations, 50 tribes)** ✅
- ✅ Balanced difficulty
- ✅ Early expansion via tribes
- ✅ Mid-game challenge from nations
- ✅ Learns both expansion and combat
- ✅ Realistic game scenario
- ✅ Good progression curve

## Why Australia is Good for Training

### 1. Size
- Not too small (like Tribes)
- Not too large (like World)
- Goldilocks zone for learning

### 2. Geography
- **Coastal areas**: Learn naval strategy
- **Inland areas**: Learn land expansion
- **Islands**: Learn transport ships
- **Varied terrain**: Learn adaptation

### 3. Nations
- 61 AI opponents (good challenge)
- Multiple fronts to manage
- Diverse strategies to counter

### 4. Training Efficiency
- Medium-sized episodes (~10-15 min full game)
- 5-minute training still effective
- Good balance of complexity vs speed

## Alternative Map Recommendations

### For Faster Training (Simpler)
1. **Tribes** - Very small, quick games
2. **Nashan** - Small, simple geography
3. **Iceland** - Small island, focused combat
4. **Baikal** - Small lake map

### For More Challenge (Later)
1. **Europe** - Medium, complex geography
2. **Asia** - Large, many nations
3. **World** - Very large, ultimate challenge

## Game Phases

### Early Game (0-5 minutes)
- **Focus**: Spawn location, initial expansion
- **Key**: Capture tribes, expand territory
- **Resources**: Build gold income
- **Military**: Basic troops

### Mid Game (5-15 minutes)
- **Focus**: Consolidation, first conflicts
- **Key**: Build structures, defend borders
- **Resources**: Maximize gold income
- **Military**: Build army, strategic attacks

### Late Game (15+ minutes)
- **Focus**: Domination, advanced warfare
- **Key**: Naval units, nukes, large armies
- **Resources**: Sustain war economy
- **Military**: Multi-front warfare

## Training Progression

### Phase 1: Master Early Game (Australia, 5 min)
- Learn to spawn well
- Expand efficiently
- Capture tribes
- Basic defense

### Phase 2: Extend to Mid Game (Australia, 10 min)
- Build structures
- Manage multiple fronts
- Attack strategies
- Resource management

### Phase 3: Full Games (Australia, unlimited)
- Advanced tactics
- Naval warfare
- Late-game units
- Victory conditions

### Phase 4: Harder Maps (Europe, Asia, World)
- Complex geography
- More opponents
- Advanced strategies
- Ultimate challenge

## Key Takeaways

1. **Difficulty = AI Intelligence**: Impossible makes nations play optimally
2. **Nations = AI Opponents**: 61 on Australia, they actively play
3. **Tribes = Neutral Territory**: Easy to capture, no AI
4. **Australia = Good Balance**: Not too easy, not too hard
5. **Start with 5 minutes**: Master early game first
6. **No Alliances**: Simplifies learning initially

## Questions?

**Q: Should I reduce nations for easier training?**
A: No, keep at default. Your AI needs to learn against multiple opponents.

**Q: Should I increase tribes?**
A: No, map default is balanced. Too many tribes makes it too easy.

**Q: Is Australia too hard to start?**
A: No, it's perfect. Smaller maps are too simple, larger too complex.

**Q: Should I enable alliances?**
A: Not initially. Add alliance logic after mastering basic gameplay.

**Q: Can I change maps during training?**
A: Yes, but start fresh training for new maps. Strategies differ by geography.
