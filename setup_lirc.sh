#!/bin/bash

# Robosapien V2 LIRC Setup Script
# This script helps set up LIRC configuration for Robosapien V2 control

echo "Robosapien V2 LIRC Setup"
echo "========================"

# Check if LIRC is installed
if ! command -v lircd &> /dev/null; then
    echo "LIRC is not installed. Installing..."
    sudo apt update
    sudo apt install -y lirc
else
    echo "LIRC is already installed"
fi

# Check if running as root for configuration
if [ "$EUID" -eq 0 ]; then
    # Copy configuration file
    echo "Copying Robosapien V2 configuration to LIRC..."
    cp robosapien.lircd.conf /etc/lirc/lircd.conf.d/
    
    # Restart LIRC service
    echo "Restarting LIRC service..."
    systemctl restart lircd
    systemctl enable lircd
    
    echo "Configuration complete!"
else
    echo "To complete setup, run the following commands as root:"
    echo "sudo cp robosapien.lircd.conf /etc/lirc/lircd.conf.d/"
    echo "sudo systemctl restart lircd"
    echo "sudo systemctl enable lircd"
fi

echo ""
echo "Hardware Setup:"
echo "1. Connect your IR transmitter to the appropriate GPIO pins"
echo "2. Make sure /boot/config.txt has the correct dtoverlay for IR"
echo "3. Example for GPIO 18: dtoverlay=gpio-ir-tx,gpio_pin=18"
echo ""
echo "Testing:"
echo "1. Run: python robosapien_controller.py"
echo "2. Check LIRC status: sudo systemctl status lircd"
echo "3. Test IR transmission: irsend SEND_ONCE robosapien wake_up"
