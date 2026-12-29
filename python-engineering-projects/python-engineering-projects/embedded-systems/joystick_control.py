#!/usr/bin/env python3
#############################################################################
# Filename    : Joystick.py
# Description : Read Joystick state
# Author      : www.freenove.com
# modification: 2020/03/09
########################################################################
import RPi.GPIO as GPIO
import time
from ADCDevice import *


Z_Pin = 12      # define Z_Pin
adc = ADCDevice() # Define an ADCDevice class object
scale = 0.05
TOL = 1
dz = 0.04


def setup():
    global adc
    if(adc.detectI2C(0x48)): # Detect the pcf8591.
        adc = PCF8591()
    elif(adc.detectI2C(0x4b)): # Detect the ads7830
        adc = ADS7830()
    else:
        print("No correct I2C address found, \n"
        "Please use command 'i2cdetect -y 1' to check the I2C address! \n"
        "Program Exit. \n");
        exit(-1)
    GPIO.setmode(GPIO.BOARD)
    GPIO.setup(Z_Pin,GPIO.IN,GPIO.PUD_UP)   # set Z_Pin to pull-up mode
def loop(pos_x, pos_y):
    while True:
        val_Z = GPIO.input(Z_Pin)       # read digital value of axis Z
        val_Y = adc.analogRead(0)          # read analog value of axis X and Y
        val_X = adc.analogRead(1)
        if val_Z == 1:  #This if statement allows the ship to increase speed if the z value is 0 or remain the same if it is 1
            Val_X = ((val_X - 128)/127)*scale  # This is the how we centered the values for x and y
            Val_Y = ((val_Y - 128)/127)* -scale # There is a negative scale value here to so if the joystick is pointed up it will be a positive value
        else:
            Val_X = (((val_X - 128)/127)*scale)*2
            Val_Y = (((val_Y - 128)/127)* -scale)*2

        if abs(Val_X) > dz:  #This if statement allows the joystick to have a deadzone so that the position will increase if it actually moved in the x
            pos_x = pos_x + Val_X # This is the equation to allow the position to change based on the x value
        else:
            Val_X = 0


        if abs(Val_Y) > dz: #This if statement allows the joystick to have a deadzone so that the  position will increase if it actually moved in the y
            pos_y = pos_y + Val_Y # This is the equation to allow the position to change based on the y value
        else:
            Val_Y = 0

        d = ((tar_x - pos_x)**2) + ((tar_y - pos_y)**2) # this equation is used to put the tolerance into the code, so that the ship does not have to be in the exact target
        if d**2 <= TOL**2:
            print("You've Reached the Target")


        #print ('value_X: %d ,\tvalue_Y: %d ,\tvalue_Z: %d'%(Val_X,Val_Y,val_Z))
        print('pos_x:',pos_x , 'pos_y:',pos_y) # this displays the current position of the ship in the x and y
        time.sleep(0.01)


def destroy():
    adc.close()
    GPIO.cleanup()

if __name__ == '__main__':
    print ('Program is starting ... ') # Program entrance
    setup()
    try: #All of these inputs are used to added the users wanted start position in x and y, along with the target in the x and y
        pos_x = float(input('Where do you start (x): '))
        pos_y = float(input('Where do you start (y): '))
        tar_x = float(input('Where is the target (x): '))
        tar_y = float(input('Where is the target (y): '))
        loop(pos_x, pos_y)
    except KeyboardInterrupt: # Press ctrl-c to end the program.
        destroy()
