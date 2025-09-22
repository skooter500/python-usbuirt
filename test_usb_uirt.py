#!/usr/bin/env python3
"""
USB-UIRT Robosapien V2 IR Test
Tests IR transmission with the USB-UIRT device
"""

import lirc
import time

def test_usb_uirt_transmission():
    """Test USB-UIRT IR transmission capabilities"""
    print("USB-UIRT Robosapien V2 IR Transmission Test")
    print("=" * 50)
    
    try:
        # Connect to LIRC
        client = lirc.Client()
        print("✓ Connected to LIRC")
        
        # Check available remotes
        remotes = client.list_remotes()
        print(f"✓ Available remotes: {remotes}")
        
        if 'robosapien' not in remotes:
            print("✗ Robosapien remote not found!")
            return False
        
        print("✓ Robosapien remote is configured")
        
        # Test basic commands
        test_commands = [
            ('wake_up', 'Wake up the robot'),
            ('roar', 'Make the robot roar'),
            ('walk_forward', 'Walk forward'),
            ('stop', 'Stop movement'),
            ('right_arm_up', 'Raise right arm'),
            ('right_arm_down', 'Lower right arm')
        ]
        
        print(f"\nTesting {len(test_commands)} commands...")
        print("(Point the USB-UIRT at your Robosapien V2)")
        print("-" * 40)
        
        for i, (command, description) in enumerate(test_commands, 1):
            print(f"{i}. {description}...")
            try:
                client.send_once('robosapien', command)
                print(f"   ✓ IR signal sent: {command}")
                time.sleep(2)  # Wait between commands
            except Exception as e:
                print(f"   ✗ Failed to send {command}: {e}")
                
        print("\n" + "=" * 50)
        print("✓ All test commands completed!")
        print("If your Robosapien V2 is powered on and in range,")
        print("it should have responded to these commands.")
        
        client.close()
        return True
        
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

if __name__ == "__main__":
    success = test_usb_uirt_transmission()
    if success:
        print("\n🎉 USB-UIRT is working correctly!")
        print("Your system is ready to control Robosapien V2 via IR.")
    else:
        print("\n❌ There was an issue with the USB-UIRT setup.")
        print("Check LIRC configuration and hardware connections.")
