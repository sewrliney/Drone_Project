from codrone_edu.drone import *
from time import *
drone = Drone()
drone.pair()

file = open("Coords", "w")

drone.takeoff()

while True:
    pos = drone.get_position_data()
    print(f"({pos})\n")
    file.write(f"({pos})\n")
    sleep(0.1)