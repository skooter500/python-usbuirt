# Robosapien V2 IR Controller

This project provides Python code to control a Robosapien V2 robot using IR commands through LIRC (Linux Infrared Remote Control).

## Files

- `robosapien_controller.py` - Main controller script with interactive interface
- `lirc_test.py` - Original test script with embedded command codes
- `robosapien.lircd.conf` - LIRC configuration file for Robosapien V2
- `setup_lirc.sh` - Setup script to configure LIRC
- `usbuirt.py` - USB-UIRT related code (if using USB-UIRT device)

## Setup Instructions

### 1. Install LIRC
```bash
sudo apt update
sudo apt install lirc
```

### 2. Configure Hardware
For Raspberry Pi with IR transmitter on GPIO 18:
```bash
# Add to /boot/config.txt
dtoverlay=gpio-ir-tx,gpio_pin=18
```

For USB-UIRT or other IR devices, configure accordingly.

### 3. Install Robosapien Configuration
```bash
# Run the setup script
sudo ./setup_lirc.sh

# Or manually:
sudo cp robosapien.lircd.conf /etc/lirc/lircd.conf.d/
sudo systemctl restart lircd
sudo systemctl enable lircd
```

### 4. Test LIRC
```bash
# Check LIRC status
sudo systemctl status lircd

# List configured remotes
irsend LIST "" ""

# Test sending a command
irsend SEND_ONCE robosapien wake_up
```

## Usage

### Interactive Controller
```bash
python robosapien_controller.py
```

This provides an interactive menu to:
- Test basic commands
- Run a demo sequence
- Send individual commands

### Available Commands

**Basic Movement:**
- `walk_forward` / `walk_backward`
- `turn_left` / `turn_right`
- `stop`

**Arm Control:**
- `left_arm_up` / `left_arm_down`
- `right_arm_up` / `right_arm_down`
- `left_arm_in` / `left_arm_out`
- `right_arm_in` / `right_arm_out`

**Hand Actions:**
- `left_hand_strike` / `right_hand_strike`
- `left_hand_sweep` / `right_hand_sweep`
- `left_hand_pickup` / `right_hand_pickup`

**Sounds:**
- `roar` / `roar2`
- `burp`
- `whistle`
- `talk_back`

**Special Moves:**
- `kung_fu`
- `bulldog`
- `punch`
- `left_kick` / `right_kick`
- `demo_1` / `demo_2`

**Power:**
- `wake_up`
- `sleep`
- `power_off`
- `reset`

## Troubleshooting

### No IR Output
1. Check hardware connections
2. Verify GPIO configuration in `/boot/config.txt`
3. Test with `sudo mode2 -d /dev/lirc0` (should show activity)

### Command Not Found
1. Verify LIRC configuration: `irsend LIST robosapien ""`
2. Check service status: `sudo systemctl status lircd`
3. Restart LIRC: `sudo systemctl restart lircd`

### Permission Issues
1. Add user to appropriate groups:
   ```bash
   sudo usermod -a -G lirc $USER
   ```
2. Reboot or log out/in for changes to take effect

## Example Code

```python
from robosapien_controller import RobosapienV2Controller

# Initialize controller
robot = RobosapienV2Controller()

# Basic commands
robot.send_command('wake_up')
robot.send_command('walk_forward', repeat=3)
robot.send_command('roar')
robot.send_command('stop')

# Clean up
robot.close()
```

## Hardware Requirements

- Linux system (Raspberry Pi recommended)
- IR transmitter (GPIO-connected or USB-UIRT)
- Robosapien V2 robot
- LIRC configured and working

## Notes

- Commands may take 1-2 seconds to execute on the robot
- Ensure clear line of sight between IR transmitter and robot
- Some commands may need to be repeated for reliability
- The robot must be powered on and in range (typically 1-3 meters)
