#!/usr/bin/env python3
"""
motor_control.py

Command-line motor control for the Raspberry Pi Zero 2 W rover.
Run it over SSH and type a command to drive the robot:

    forward | backward | left | right | stop | quit

Optionally add a duration in seconds, e.g. "forward 2" moves forward for
2 seconds and then stops. Without a duration the rover keeps moving until
the next command.

Hardware: Raspberry Pi Zero 2 W, TB6612FNG motor driver, 2 DC motors.

Wiring (BCM GPIO numbers; physical header pin in brackets):

    Pi Zero 2 W            TB6612FNG
    ------------------     ---------------------------------
    GPIO17 (pin 11)   -->  AIN1   left motor direction
    GPIO27 (pin 13)   -->  AIN2   left motor direction
    GPIO18 (pin 12)   -->  PWMA   left motor speed
    GPIO22 (pin 15)   -->  BIN1   right motor direction
    GPIO23 (pin 16)   -->  BIN2   right motor direction
    GPIO13 (pin 33)   -->  PWMB   right motor speed
    GPIO24 (pin 18)   -->  STBY   driver enable (HIGH = on)
    3.3 V  (pin 1)    -->  VCC    logic supply
    GND    (pin 6)    -->  GND    common ground with the motor battery
    Motor battery +   -->  VM     motor supply
    Motor A           -->  AO1, AO2        Motor B  -->  BO1, BO2

Run:
    python3 motor_control.py

Author: P Hareesh Kumar
"""

import time

from gpiozero import Motor, OutputDevice

# BCM GPIO pins (see the wiring table above)
LEFT_IN1 = 17      # AIN1: left motor, forward input
LEFT_IN2 = 27      # AIN2: left motor, backward input
LEFT_EN = 18       # PWMA: left motor speed (PWM)
RIGHT_IN3 = 22     # BIN1: right motor, forward input
RIGHT_IN4 = 23     # BIN2: right motor, backward input
RIGHT_EN = 13      # PWMB: right motor speed (PWM)
STBY_PIN = 24      # STBY: must be HIGH to enable the driver
                   # (set to None if STBY is tied directly to 3.3 V)

# Motor speed (0.0 to 1.0)
DRIVE_SPEED = 0.6
TURN_SPEED = 0.5

HELP_TEXT = """
Commands:
  forward  [seconds]   move forward
  backward [seconds]   move backward
  left     [seconds]   turn left on the spot
  right    [seconds]   turn right on the spot
  stop                 stop the motors
  help                 show this list
  quit                 stop and exit
"""

# Short aliases for each command
ALIASES = {
    'f': 'forward', 'w': 'forward',
    'b': 'backward', 's': 'backward',
    'l': 'left', 'a': 'left',
    'r': 'right', 'd': 'right',
    'x': 'stop',
    'q': 'quit', 'exit': 'quit',
    'h': 'help', '?': 'help',
}


class RoverMotors:
    def __init__(self):
        # STBY must be HIGH, otherwise the TB6612FNG keeps both motors off
        self.standby = (OutputDevice(STBY_PIN, initial_value=True)
                        if STBY_PIN is not None else None)
        self.left = Motor(forward=LEFT_IN1, backward=LEFT_IN2, enable=LEFT_EN)
        self.right = Motor(forward=RIGHT_IN3, backward=RIGHT_IN4, enable=RIGHT_EN)

    def forward(self):
        self.left.forward(DRIVE_SPEED)
        self.right.forward(DRIVE_SPEED)

    def backward(self):
        self.left.backward(DRIVE_SPEED)
        self.right.backward(DRIVE_SPEED)

    def left_turn(self):
        self.left.backward(TURN_SPEED)
        self.right.forward(TURN_SPEED)

    def right_turn(self):
        self.left.forward(TURN_SPEED)
        self.right.backward(TURN_SPEED)

    def stop(self):
        self.left.stop()
        self.right.stop()

    def close(self):
        self.stop()
        self.left.close()
        self.right.close()
        if self.standby is not None:
            self.standby.off()       # put the driver back in standby
            self.standby.close()


def run_command(motors, command, duration):
    """Execute one command; returns False when the program should exit."""
    if command == 'forward':
        motors.forward()
    elif command == 'backward':
        motors.backward()
    elif command == 'left':
        motors.left_turn()
    elif command == 'right':
        motors.right_turn()
    elif command == 'stop':
        motors.stop()
        print('Stopped')
        return True
    elif command == 'help':
        print(HELP_TEXT)
        return True
    elif command == 'quit':
        return False
    else:
        print(f"Unknown command '{command}'. Type 'help' for the list.")
        return True

    print(f'Moving {command}')
    if duration is not None:
        time.sleep(duration)
        motors.stop()
        print('Stopped')
    return True


def main():
    motors = RoverMotors()
    print('Rover motor control ready.')
    print(HELP_TEXT)

    try:
        while True:
            try:
                line = input('command> ').strip().lower()
            except EOFError:
                break
            if not line:
                continue

            parts = line.split()
            command = ALIASES.get(parts[0], parts[0])

            duration = None
            if len(parts) > 1:
                try:
                    duration = float(parts[1])
                except ValueError:
                    print("Duration must be a number of seconds, e.g. 'forward 2'.")
                    continue

            if not run_command(motors, command, duration):
                break
    except KeyboardInterrupt:
        print()
    finally:
        motors.close()
        print('Motors stopped. Bye!')


if __name__ == '__main__':
    main()
