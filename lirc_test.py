import lirc
import time
import subprocess

class RobosapienV2Controller:
    def __init__(self):
        """Initialize the LIRC client for Robosapien V2 control"""
        self.remote_name = "robosapien"  # You may need to adjust this based on your LIRC config
        
        # Try to create LIRC client
        try:
            self.client = lirc.Client()
            self.connected = True
            print("✓ LIRC client connected")
        except Exception as e:
            print(f"⚠ LIRC connection failed: {e}")
            self.connected = False
            self.client = None
        
        # Check if robosapien remote is configured
        self.remote_configured = False
        if self.connected:
            try:
                remotes = self.client.list_remotes()
                self.remote_configured = self.remote_name in remotes
                if not self.remote_configured:
                    print(f"Warning: Remote '{self.remote_name}' not found in LIRC")
                    print(f"Available remotes: {remotes}")
                    print("Install robosapien.lircd.conf for full functionality")
                else:
                    print(f"✓ Remote '{self.remote_name}' is configured")
                    # List available keys for the remote
                    try:
                        keys = self.client.list_remote_keys(self.remote_name)
                        print(f"✓ Found {len(keys)} keys for {self.remote_name}")
                    except Exception as e:
                        print(f"⚠ Could not list keys: {e}")
            except Exception as e:
                print(f"Error checking remotes: {e}")
                self.remote_configured = False
        
        # Robosapien V2 IR command codes and their mappings
        self.commands = {
            # Basic movement
            'turn_right': '0x01',
            'right_arm_up': '0x02', 
            'right_arm_out': '0x03',
            'tilt_body_right': '0x04',
            'right_arm_down': '0x05',
            'right_arm_in': '0x06',
            'walk_forward': '0x07',
            'walk_backward': '0x08',
            'turn_left': '0x09',
            'left_arm_up': '0x0A',
            'left_arm_out': '0x0B',
            'tilt_body_left': '0x0C',
            'left_arm_down': '0x0D',
            'left_arm_in': '0x0E',
            'stop': '0x0F',
            
            # Advanced functions
            'right_hand_strike': '0x10',
            'right_hand_sweep': '0x11',
            'burp': '0x12',
            'right_hand_pickup': '0x13',
            'lean_backward': '0x14',
            'left_hand_strike': '0x15',
            'talk_back': '0x16',
            'left_hand_sweep': '0x17',
            'left_hand_pickup': '0x18',
            'bulldog': '0x19',
            'sleep': '0x1A',
            
            # More commands
            'roar': '0x1B',
            'right_hand_thump': '0x1C',
            'right_hand_throw': '0x1D',
            'kung_fu': '0x1E',
            'oops': '0x1F',
            'left_hand_thump': '0x20',
            'left_hand_throw': '0x21',
            'punch': '0x22',
            'right_kick': '0x23',
            'left_kick': '0x24',
            'demo_1': '0x25',
            'demo_2': '0x26',
            'power_off': '0x27',
            
            # Sonic commands
            'whistle': '0x28',
            'roar2': '0x29',
            'listen': '0x2A',
            'guard': '0x2B',
            'wake_up': '0x2C',
            'reset': '0x2D'
        }
    
    def send_command_via_irsend(self, command_name, repeat=1):
        """Send command using irsend command line tool"""
        try:
            for _ in range(repeat):
                # Use irsend command line tool
                cmd = ['irsend', 'SEND_ONCE', self.remote_name, command_name]
                result = subprocess.run(cmd, capture_output=True, text=True)
                
                if result.returncode == 0:
                    print(f"Sent via irsend: {command_name}")
                else:
                    print(f"irsend error: {result.stderr.strip()}")
                    return False
                
                if repeat > 1:
                    time.sleep(0.1)
            return True
        except Exception as e:
            print(f"Error using irsend: {e}")
            return False
    
    def send_command(self, command_name, repeat=1):
        """Send an IR command to the Robosapien V2"""
        if command_name not in self.commands:
            print(f"Unknown command: {command_name}")
            print(f"Available commands: {list(self.commands.keys())}")
            return False
        
        # Method 1: Try LIRC send_once if remote is configured and connected
        if self.connected and self.remote_configured:
            try:
                for _ in range(repeat):
                    self.client.send_once(self.remote_name, command_name)
                    print(f"✓ Sent via LIRC: {command_name}")
                    if repeat > 1:
                        time.sleep(0.1)
                return True
            except Exception as e:
                print(f"LIRC send_once failed: {e}")
        
        # Method 2: Try irsend command line tool
        if self.remote_configured:
            print("Trying irsend command line tool...")
            if self.send_command_via_irsend(command_name, repeat):
                return True
        
        # Method 3: Show what would be sent
        print(f"Would send: {command_name} with code {self.commands[command_name]}")
        if not self.connected:
            print("Note: LIRC connection failed")
        if not self.remote_configured:
            print("Note: Configure LIRC with robosapien.lircd.conf for actual transmission")
        return False
    
    def list_commands(self):
        """List all available Robosapien V2 commands"""
        print("Available Robosapien V2 commands:")
        for cmd in sorted(self.commands.keys()):
            print(f"  {cmd}")
    
    def demo_sequence(self):
        """Perform a demonstration sequence"""
        print("Starting Robosapien V2 demo sequence...")
        
        demo_commands = [
            ('wake_up', 1),
            ('walk_forward', 2),
            ('turn_right', 1),
            ('walk_forward', 2),
            ('turn_left', 1),
            ('right_arm_up', 1),
            ('right_hand_strike', 1),
            ('right_arm_down', 1),
            ('roar', 1),
            ('stop', 1)
        ]
        
        for cmd, repeats in demo_commands:
            self.send_command(cmd, repeats)
            time.sleep(1)  # Wait between commands
        
        print("Demo sequence completed!")
    
    def close(self):
        """Close the LIRC client"""
        if self.connected and self.client:
            self.client.close()
            print("LIRC client closed")

# Initialize the controller
print("Initializing Robosapien V2 controller...")
robot = RobosapienV2Controller()

try:
    # List available commands
    robot.list_commands()
    
    print("\nTesting basic commands...")
    
    # Test basic commands
    robot.send_command('wake_up')
    time.sleep(2)
    
    robot.send_command('walk_forward', 3)
    time.sleep(1)
    
    robot.send_command('stop')
    time.sleep(1)
    
    robot.send_command('roar')
    time.sleep(2)
    
    # Uncomment the line below to run a full demo sequence
    # robot.demo_sequence()
    
except Exception as e:
    print(f"Error during robot control: {e}")

finally:
    # Clean up
    robot.close()
    print("Robosapien V2 controller closed")