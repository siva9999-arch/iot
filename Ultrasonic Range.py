from gpiozero import DistanceSensor
from datetime import datetime
import time

ultrasonic = DistanceSensor(echo=17, trigger=4, threshold_distance=0.9)

def hello():
    print("Hello")
    
def bye():
    print("Bye")
           
ultrasonic.when_in_range = hello
ultrasonic.when_out_of_range = bye
           
while True:
    now = datetime.now()
    ultrasonic.wait_for_in_range()
    print("In_range_at",now)
    ultrasonic.wait_for_out_of_range()
    print("Out_of_range_at",now)