import lirc
import time

class RobosapienV2Controller:
    def __init__(self):
        """Initialize the LIRC client for Robosapien V2 control"""
        self.client = lirc.Client()
        self.remote_name = "robosapien"  # Must match the name in the LIRC config file
        
        # Check if remote is available
        try:
            remotes = self.client.list_remotes()
            print(f"Available remotes: {remotes}")
            if self.remote_name not in remotes:
                print(f"Warning: Remote '{self.remote_name}' not found in LIRC configuration")
                print("Make sure robosapien.lircd.conf is installed and LIRC is restarted")
        except Exception as e:
            print(f"Error checking remotes: {e}")
    
    def send_command(self, command_name, repeat=1):
        """Send an IR command to the Robosapien V2 using LIRC's send_once"""
        try:
            for i in range(repeat):
                self.client.send_once(self.remote_name, command_name)
                print(f"Sent command: {command_name} (attempt {i+1}/{repeat})")
                if repeat > 1 and i < repeat - 1:
                    time.sleep(0.2)  # Small delay between repeats
            return True
        except Exception as e:
            print(f"Error sending command {command_name}: {e}")
            print(f"Make sure:")
            print(f"1. LIRC is running (sudo systemctl status lircd)")
            print(f"2. Remote '{self.remote_name}' is configured")
            print(f"3. IR transmitter is connected and working")
            return False
    
    def list_available_commands(self):
        """List commands available for the configured remote"""
        try:
            commands = self.client.list_remote_keys(self.remote_name)
            print(f"Available commands for {self.remote_name}:")
            for cmd in sorted(commands):
                print(f"  {cmd}")
            return commands
        except Exception as e:
            print(f"Error listing commands: {e}")
            return []
    
    def test_basic_commands(self):
        """Test basic Robosapien V2 commands"""
        print("Testing basic Robosapien V2 commands...")
        
        test_sequence = [
            ('wake_up', "Wake up the robot"),
            ('walk_forward', "Walk forward"),
            ('stop', "Stop movement"),
            ('turn_right', "Turn right"),
            ('stop', "Stop turning"),
            ('roar', "Make roar sound"),
            ('right_arm_up', "Raise right arm"),
            ('right_arm_down', "Lower right arm")
        ]
        
        for command, description in test_sequence:
            print(f"\n{description}...")
            success = self.send_command(command)
            if success:
                time.sleep(2)  # Wait for command to complete
            else:
                print(f"Failed to send {command}")
                break
    
    def demo_sequence(self):
        """Perform a demonstration sequence"""
        print("Starting Robosapien V2 demo sequence...")
        
        demo_commands = [
            ('wake_up', "Waking up robot"),
            ('walk_forward', "Walking forward"),
            ('walk_forward', "Continue walking"),
            ('stop', "Stopping"),
            ('turn_right', "Turning right"),
            ('roar', "Roaring"),
            ('right_hand_strike', "Right hand strike"),
            ('left_hand_strike', "Left hand strike"),
            ('kung_fu', "Kung fu moves"),
            ('stop', "Final stop")
        ]
        
        for command, description in demo_commands:
            print(f"\n{description}...")
            self.send_command(command)
            time.sleep(2)  # Wait between commands
        
        print("\nDemo sequence completed!")
    
    def close(self):
        """Close the LIRC client"""
        self.client.close()

def main():
    print("Robosapien V2 Controller")
    print("=" * 30)
    
    # Initialize the controller
    robot = RobosapienV2Controller()
    
    try:
        # List available commands
        print("\nChecking available commands...")
        commands = robot.list_available_commands()
        
        if not commands:
            print("\nNo commands found. Please check LIRC configuration.")
            return
        
        print(f"\nFound {len(commands)} commands")
        
        # Ask user what to do
        print("\nOptions:")
        print("1. Test basic commands")
        print("2. Run demo sequence")
        print("3. Send individual command")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            robot.test_basic_commands()
        elif choice == "2":
            robot.demo_sequence()
        elif choice == "3":
            command = input("Enter command name: ").strip()
            if command in commands:
                robot.send_command(command)
            else:
                print(f"Command '{command}' not found")
        elif choice == "4":
            print("Exiting...")
        else:
            print("Invalid choice")
            
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        robot.close()
        print("Robosapien V2 controller closed")

if __name__ == "__main__":
    main()
