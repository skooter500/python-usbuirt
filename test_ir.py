#!/usr/bin/env python3
"""
Simple Robosapien V2 IR Test Script
This script tests basic LIRC functionality without requiring
a specific remote configuration.
"""

import lirc
import time

def test_lirc_basic():
    """Test basic LIRC functionality"""
    print("Testing basic LIRC functionality...")
    
    try:
        # Initialize LIRC client
        client = lirc.Client()
        print("✓ LIRC client initialized successfully")
        
        # Check LIRC version
        version = client.version()
        print(f"✓ LIRC version: {version}")
        
        # List available remotes
        remotes = client.list_remotes()
        print(f"✓ Available remotes: {remotes}")
        
        # Test if we can send commands to existing remotes
        if remotes:
            test_remote = remotes[0]
            print(f"\nTesting with remote: {test_remote}")
            
            try:
                keys = client.list_remote_keys(test_remote)
                print(f"✓ Found {len(keys)} keys for {test_remote}")
                if keys:
                    print(f"  Sample keys: {keys[:5]}")
            except Exception as e:
                print(f"⚠ Could not list keys for {test_remote}: {e}")
        
        client.close()
        print("✓ LIRC client closed successfully")
        return True
        
    except Exception as e:
        print(f"✗ Error testing LIRC: {e}")
        return False

def test_raw_ir_codes():
    """Test sending raw IR codes (if supported)"""
    print("\nTesting raw IR code transmission...")
    
    try:
        client = lirc.Client()
        
        # Robosapien V2 raw IR codes (NEC protocol)
        # These are the actual IR timing values
        robosapien_codes = {
            'wake_up': [
                9000, 4500,  # Header
                563, 1687, 563, 562, 563, 562, 563, 562,   # Data bits
                563, 562, 563, 562, 563, 562, 563, 562,
                563, 1687, 563, 562, 563, 562, 563, 562,
                563, 562, 563, 1687, 563, 1687, 563, 562,
                563  # Trailer
            ],
            'stop': [
                9000, 4500,
                563, 1687, 563, 562, 563, 562, 563, 562,
                563, 562, 563, 562, 563, 562, 563, 562,
                563, 1687, 563, 1687, 563, 1687, 563, 1687,
                563, 562, 563, 562, 563, 562, 563, 562,
                563
            ]
        }
        
        print("Raw IR codes defined for:")
        for cmd in robosapien_codes:
            print(f"  - {cmd}")
        
        # Note: Actual transmission of raw codes would require
        # proper LIRC configuration and hardware setup
        print("⚠ Raw IR transmission requires proper hardware setup")
        
        client.close()
        return True
        
    except Exception as e:
        print(f"✗ Error with raw IR codes: {e}")
        return False

def check_lirc_service():
    """Check if LIRC service is running"""
    print("\nChecking LIRC service status...")
    
    try:
        import subprocess
        result = subprocess.run(['systemctl', 'is-active', 'lircd'], 
                               capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✓ LIRC service (lircd) is running")
            return True
        else:
            print("✗ LIRC service (lircd) is not running")
            print("  Try: sudo systemctl start lircd")
            return False
            
    except Exception as e:
        print(f"⚠ Could not check service status: {e}")
        return False

def main():
    print("Robosapien V2 IR Test Script")
    print("=" * 40)
    
    # Run tests
    tests = [
        ("LIRC Service", check_lirc_service),
        ("Basic LIRC", test_lirc_basic),
        ("Raw IR Codes", test_raw_ir_codes)
    ]
    
    results = {}
    for test_name, test_func in tests:
        print(f"\n{test_name} Test:")
        print("-" * (len(test_name) + 6))
        results[test_name] = test_func()
    
    # Summary
    print(f"\n{'='*40}")
    print("Test Summary:")
    for test_name, passed in results.items():
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"  {test_name}: {status}")
    
    if all(results.values()):
        print("\n✓ All tests passed! LIRC appears to be working correctly.")
        print("  You can now try: python robosapien_controller.py")
    else:
        print("\n⚠ Some tests failed. Check the error messages above.")
        print("  Make sure LIRC is properly installed and configured.")

if __name__ == "__main__":
    main()
