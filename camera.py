from datetime import datetime


from picamera2 import Picamera2
import time

picam2 = Picamera2() #intialize camara

config = picam2.create_still_configuration()
picam2.configure(config)

picam2.start()
time.sleep(2)

metadata = picam2.capture_file("image.jpg")
print(metadata)

picam2.stop()

print("Picture saved as image.jpg")