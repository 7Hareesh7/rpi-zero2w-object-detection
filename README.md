# Real-Time Object Detection on a Raspberry Pi Zero 2 W Rover

A small rover that runs real-time YOLOv5n object detection on a Raspberry Pi Zero 2 W and is driven remotely over SSH. The model is converted from FP32 to INT8 with post-training quantization and run with the TensorFlow Lite runtime.

Published in IRJAEM (December 2025): *Real-Time Object Detection Using Raspberry Pi Zero 2 W: An Optimized Approach*, Vol. 3, Issue 12, pp. 3401-3405. DOI: [10.47392/IRJAEM.2025.0537](https://doi.org/10.47392/IRJAEM.2025.0537). Presented at Smartworld 2025.

## Results (from the paper)

- Model size reduced by 74.6%, from 7.5 MB to 1.9 MB
- 2.06x faster inference, up to 7.4 FPS on the Pi Zero 2 W
- Only 0.4% loss in mAP@0.50

## Hardware

- Raspberry Pi Zero 2 W with a CSI camera module
- TB6612FNG motor driver and two DC motors
- Motor battery

## What is in this repo

| File | Purpose |
|------|---------|
| `motor_control.py` | Command-line motor control for driving the rover over SSH |

## Wiring (BCM GPIO numbers)

| Pi Zero 2 W | TB6612FNG | Function |
|-------------|-----------|----------|
| GPIO17 (pin 11) | AIN1 | Left motor direction |
| GPIO27 (pin 13) | AIN2 | Left motor direction |
| GPIO18 (pin 12) | PWMA | Left motor speed |
| GPIO22 (pin 15) | BIN1 | Right motor direction |
| GPIO23 (pin 16) | BIN2 | Right motor direction |
| GPIO13 (pin 33) | PWMB | Right motor speed |
| GPIO24 (pin 18) | STBY | Driver enable (HIGH = on) |
| 3.3 V (pin 1) | VCC | Logic supply |
| GND (pin 6) | GND | Common ground with the motor battery |
| Motor battery + | VM | Motor supply |

Motor A connects to AO1/AO2 and motor B to BO1/BO2.

## Driving the rover

Install the GPIO library if needed (it is included on Raspberry Pi OS):

```bash
sudo apt install python3-gpiozero
```

Connect over SSH and run:

```bash
python3 motor_control.py
```

Commands: `forward`, `backward`, `left`, `right`, `stop`, `help`, `quit`. Add a duration in seconds, for example `forward 2`, to move for 2 seconds and then stop. Short aliases are available (`w`, `s`, `a`, `d`, `x`, `q`).

Speeds are set at the top of the script (`DRIVE_SPEED`, `TURN_SPEED`).

## Author

P Hareesh Kumar, B.E. Mechatronics, Hindusthan College of Engineering and Technology, Coimbatore.
Portfolio: https://7hareesh7.github.io
