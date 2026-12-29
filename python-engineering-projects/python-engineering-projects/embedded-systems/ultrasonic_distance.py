#!/usr/bin/env python3
########################################################################
# Filename    : UltrasonicRanging.py
# Description : Get distance via UltrasonicRanging sensor
# auther      : www.freenove.com
# modification: 2019/12/28
########################################################################
import RPi.GPIO as GPIO
import time
import csv
from pathlib import Path

LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_DIR.mkdir(exist_ok=True)


trigPin = 16
echoPin = 18
MAX_DISTANCE = 220          # define the maximum measuring distance, unit: cm
timeOut = MAX_DISTANCE*60   # calculate timeout according to the maximum measuring distance


def pulseIn(pin,level,timeOut): # obtain pulse time of a pin under timeOut
    t0 = time.time()
    while(GPIO.input(pin) != level):
        if((time.time() - t0) > timeOut*0.000001):
            return 0;
    t0 = time.time()
    while(GPIO.input(pin) == level):
        if((time.time() - t0) > timeOut*0.000001):
            return 0;
    pulseTime = (time.time() - t0)*1000000
    return pulseTime

def getSonar():     # get the measurement results of ultrasonic module,with unit: cm
    GPIO.output(trigPin,GPIO.HIGH)      # make trigPin output 10us HIGH level
    time.sleep(0.00001)     # 10us
    GPIO.output(trigPin,GPIO.LOW) # make trigPin output LOW level
    pingTime = pulseIn(echoPin,GPIO.HIGH,timeOut)   # read plus time of echoPin
    distance = pingTime * 340.0 / 2.0 / 10000.0     # calculate distance with sound speed 340m/s
    return distance

def setup():
    GPIO.setmode(GPIO.BOARD)      # use PHYSICAL GPIO Numbering
    GPIO.setup(trigPin, GPIO.OUT)   # set trigPin to OUTPUT mode
    GPIO.setup(echoPin, GPIO.IN)    # set echoPin to INPUT mode




def loop():
    #Created t to give an exact time in between each pulse
    t = time.time()
    #This created the .txt file and creates two columns for time and distance
    with open(LOG_DIR / "Time_v_Distance.txt", "w") as f:
        f.write("time_s\tDistance_cm\n")
        #This creates the .csv file and writes two columns for time and distance
        with open(LOG_DIR / "Time_v_Distance.csv", "w", newline="") as f1:
            writer = csv.writer(f1)
            writer.writerow(["Time_s", "Distance_cm"])
            #This while loop takes the distance and exact time from each pulse and writes it into the .txt and .csv files, then prints on the terminal what the distance is
            #t1 is the exact time taking the t value taken outside the loop and the time.time, which changes each time the loop iterates, and gives us an exact time
            while(True):
                distance = getSonar() # get distance
                t1 = (time.time()-t)
                f.write(f"{t1:.2f}\t{distance:.2f}\n")
                writer.writerow([t1, distance])
                print ("The distance is : %.2f cm"%(distance))
                time.sleep(0.1)


if __name__ == '__main__':     # Program entrance
    print ('Program is starting...')
    setup()
    try:
        loop()
    except KeyboardInterrupt:  # Press ctrl-c to end the program.
        print(f"Data written under {LOG_DIR}") #This is a good way of knowing the program is running without error
        GPIO.cleanup()         # release GPIO resource
