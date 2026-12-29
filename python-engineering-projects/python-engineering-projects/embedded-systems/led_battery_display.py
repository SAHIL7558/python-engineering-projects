# Description : Use LEDBar Graph(10 LED)
# auther      : www.freenove.com
# modification: 2019/12/28
########################################################################
import RPi.GPIO as GPIO
import time


ledPins = [11, 12, 13, 15, 16, 18, 22, 3, 5, 24]


def setup():
    GPIO.setmode(GPIO.BOARD)        # use PHYSICAL GPIO Numbering
    GPIO.setup(ledPins, GPIO.OUT)   # set all ledPins to OUTPUT mode
    GPIO.output(ledPins, GPIO.HIGH) # make all ledPins output HIGH level, turn off all led


# This function, called battery, was made to represent each battery percentage to which LEDs should be on
#e.g the battery percentage is 57%, therefore 5 LEDs will be on
def battery(percent):
    if 0 < percent < 10:
        ledon=[ledPins[0]]
    elif 0 < percent < 20:
        ledon=ledPins[0:1]
    elif 0 < percent < 30:
        ledon=ledPins[0:2]
    elif 0 < percent < 40:
        ledon=ledPins[0:3]
    elif 0 < percent < 50:
        ledon=ledPins[0:4]
    elif 0 < percent < 60:
        ledon=ledPins[0:5]
    elif 0 < percent < 70:
        ledon=ledPins[0:6]
    elif 0 < percent < 80:
        ledon=ledPins[0:7]
    elif 0 < percent < 90:
        ledon=ledPins[0:8]
    elif 0 < percent < 100:
        ledon=ledPins[0:9]
    return ledon


# This function, called lightup, takes the battery function and takes the information of which LEDs
# represent what percentage and tell the light bar to light which LEDs in a row and how many in a row
# while loop to keep the LEDs on
def lightup():
    while True:
        ledon = battery(45)
        for pin in ledon:
            GPIO.output(pin, GPIO.LOW)


def destroy():
    GPIO.cleanup()                     # Release all GPIO


if __name__ == '__main__':     # Program entrance
    print ('Program is starting...')
    setup()
    try:
        lightup()
    except KeyboardInterrupt:  # Press ctrl-c to end the program.
        destroy()
