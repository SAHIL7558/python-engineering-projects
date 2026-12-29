# Embedded Systems and Sensor Data Acquisition

Four Raspberry Pi exercises from ESSE 2220.

| Script | Lab | Purpose |
| --- | --- | --- |
| `gpio_debounce.py` | Lab 2, Part 1 | Toggle an LED using a button callback; compare debounce intervals |
| `led_battery_display.py` | Lab 2, Part 2 | Use an LED bar to represent an example battery percentage |
| `joystick_control.py` | Lab 4 | Process analog joystick inputs, adjust scale and dead zone, and track a simulated 2D position |
| `ultrasonic_distance.py` | Lab 5 | Measure distance and log time-stamped readings to CSV and TXT |

## Run

Use the Raspberry Pi and appropriate original lab wiring. Review the pin assignments and component electrical requirements before running; this is not intended to control real spacecraft or other machinery.

Install the GPIO library on the compatible Pi using the documented setup for your hardware. For a compatible environment with pip, the dependency is listed in `requirements.txt`. The joystick exercise additionally requires the course's `ADCDevice` module and supported ADC hardware; the module is not included.

From this folder:

```bash
python ultrasonic_distance.py
python gpio_debounce.py
python joystick_control.py
python led_battery_display.py
```

Run one script at a time, and Ctrl+C to stop. The ultrasonic script writes two files in the script-relative `logs/` folder; existing logs of the same names are overwritten. The LED percentage display is the original fixed 45% lab demonstration, not a complete battery-management system.

## Evidence

The team evaluated button debounce settings in the lab and selected 100 ms for the tested circuit. The ultrasonic exercise recorded time and distance, which were subsequently visualized in a spreadsheet. No hardware or original output files accompany this repository.

Original Freenove starter-code author notices are retained in the scripts. Review the course and starter-code sharing terms before distributing this material.
