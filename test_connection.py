"""Test connection to OpenFront game server."""

import sys
import time
from config import SERVER_CONFIG, GAME_CONFIG
from environment import GameClient


def test_connection():
    """Test WebSocket connection to game server."""
    print("=" * 60)
    print("OpenFront Connection Test")
    print("=" * 60)
    print(f"Server URL: {SERVER_CONFIG['url']}")
    print(f"Username: {SERVER_CONFIG['username']}")
    print("=" * 60)
    
    # Create client
    client = GameClient(
        server_url=SERVER_CONFIG['url'],
        username=SERVER_CONFIG['username'],
        clan_tag=SERVER_CONFIG.get('clanTag'),
        token=SERVER_CONFIG.get('token')  # None for guest play
    )
    
    # Track connection status
    connection_successful = False
    game_started = False
    error_occurred = False
    
    def on_start(game_info):
        nonlocal game_started
        game_started = True
        print("\n✅ Game started successfully!")
        print(f"Game ID: {game_info.get('gameID')}")
        print(f"Players: {len(game_info.get('players', []))}")
    
    def on_error(error):
        nonlocal error_occurred
        error_occurred = True
        print(f"\n❌ Error: {error}")
    
    # Register callbacks
    client.on_start(on_start)
    client.on_error(on_error)
    
    # Attempt connection
    print("\nConnecting to server...")
    try:
        connected = client.connect(GAME_CONFIG)
        
        if connected:
            connection_successful = True
            print("✅ WebSocket connected!")
            
            # Wait for game to start (or timeout)
            print("\nWaiting for game to start...")
            timeout = 30
            start_time = time.time()
            
            while not game_started and not error_occurred:
                if time.time() - start_time > timeout:
                    print("⚠️  Timeout waiting for game start")
                    break
                time.sleep(0.5)
            
        else:
            print("❌ Failed to connect")
            
    except Exception as e:
        print(f"❌ Connection error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Cleanup
        if client.connected:
            client.disconnect()
    
    # Summary
    print("\n" + "=" * 60)
    print("Connection Test Summary")
    print("=" * 60)
    print(f"WebSocket Connection: {'✅ Success' if connection_successful else '❌ Failed'}")
    print(f"Game Started: {'✅ Yes' if game_started else '❌ No'}")
    print(f"Errors: {'❌ Yes' if error_occurred else '✅ None'}")
    print("=" * 60)
    
    if connection_successful and game_started:
        print("\n🎉 Connection test PASSED! You can start training.")
        return 0
    else:
        print("\n⚠️  Connection test FAILED. Check the troubleshooting guide.")
        print("\nCommon issues:")
        print("1. Server not running (if local)")
        print("2. Wrong URL (check ngrok URL)")
        print("3. Firewall blocking connection")
        print("4. Invalid game configuration")
        return 1


if __name__ == "__main__":
    sys.exit(test_connection())
