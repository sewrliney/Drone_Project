from ollama import *

#ollama_drone = Drone()
#ollama_drone.pair()

ollama_prompt = "move_drone"

# If the Mode has been set to normal it will be controled only by Ollama

def normal():
    """ Run Just on Ollama Commands """
    def main():
        drone_bat = 77  # ollama_drone.get_battery_percentage()
        while True:
            request1 = request_ollama(f"move_drone {drone_bat}%")
            if request1 == "LAND":
                break
            request2 = decypher_ollama_request(request1)
            # Parsing The Ollama Info to the Drone
            # parse(request, ollama_drone)
            update_Ollama_Text_Box(f"{request1}",ollama_txt_box)
            drone_bat -=10

    window, ollama_txt_box = mainUI()
    threading.Thread(target=main(), daemon=False).start()
    window.mainloop()

# If the Mode has been set to test1 it will be controlled by the Test Commands to make sure the drone will work properly

# IGNORE
def test1():
    """ Run Via Test Commands """
    asking = True
    while asking:
        dist = int(input("Distance\t"))
        direction = input("Direction\t")
        speed = int(input("speed\t"))

        parse([dist,direction,speed])
def test2():
    while True:
        print(request_ollama(input("O:\t")))


# MAIN LOOP
while True:
    mode = input("mode:\t")
    if mode.lower() =="normal":
        normal()
        break
    elif mode.lower() == "test1":
        test1()
        break
    elif mode.lower() == "test2":
        test2()
        break