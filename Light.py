import grovepi
def read_light_sensor():
        light_value = grovepi.analogRead(1)
        print (light_value)

read_light_sensor()