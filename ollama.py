from codrone_edu.drone import *
import requests, tkinter as tk, threading

urlCode = '5b36'
ollama_version = "codrone_v2"
url = f"https://{urlCode}-23-249-74-176.ngrok-free.app/api/generate"

Chat_History = [

]

# ////////// Retrieve Ollama Input \\\\\\\\\\

def request_ollama(prompt, model=ollama_version, Drone_BAT, DroneLOC):
    """Send ollama http request and prompt"""
    prompt = f"{Chat_History}\nmove_drone {Drone_BAT} {DroneLOC}"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }
    response = requests.post(url, json=payload)
    Chat_History.append(f"USER: move_drone {Drone_BAT} {DroneLOC}\n"
                        f"AI: {response}\n")
    return response.json()["response"]

def decypher_ollama_request(ollama_request:str):
    """expand the ollama response"""2
t
    direction = None
    movement=None
    speed=None


    ollama_request = ollama_request.strip().split()
    if ollama_request == "LAND":
        return ollama_request
    # Amount to move
    movement = float(ollama_request[0])
    # Find the direction Ollama wants to move
    direction = ollama_request[1]
    # Find the amount ollama wants to move
    speed = float(ollama_request[2])
    return movement,direction,speed


# ////////////// Move Drone \\\\\\\\\\\\\\\\\\

def start_drone(drone):
    """Start Drone"""
    drone.takeoff()

def land_drone(drone):
    """ Land Drone"""
    drone.land()

def current_coordinates(drone):
    """Return the Drone coordinates"""
    return drone.get_position_data()

def move_drone_up(drone, distance):
    """Move the Drone up"""
    # drone.throttle(distance)

def move_drone_down(drone, distance):
    print('moving down')
    # drone.throttle(abs(distance))

def move_drone_forward(drone, distance, speed):
    """Move drone Forward"""
    print('moving forwards')
    # drone.pitch(distance)
    # drone.speed(speed)
    # drone.throttle(speed)

def move_drone_backward(drone, distance, speed):
    """Move Drone Backwards"""
    print('moving backwards')
    # drone.pitch(abs(distance))
    # drone.speed(speed)
    # drone.throttle(speed)

def move_drone_right(drone, distance, speed):
    print('moving right')
    # drone.roll(distance)
    # drone.throttle(speed)
    # drone.speed(speed)

def move_drone_left(drone,distance,speed):
    print('moving left')
    # drone.roll(abs(distance))
    # drone.throttle(speed)
    # drone.speed(speed)

def rotate_drone_right(drone,distance):
    print('rotating Right')
    # drone.yaw(distance)

def rotate_drone_left(drone,distance):
    print('rotate left')
    # drone.yaw(abs(distance))

# Command the Move Functions

def parse(inputs: list, drone=None):
    dist = inputs[0]
    direction = inputs[1].lower()
    speed = inputs[2]
    if direction == "forward":
        move_drone_forward(drone, dist,speed)
    elif direction == "backward":
        move_drone_backward(drone, dist,speed)
    elif direction == "left":
        move_drone_left(drone, dist, speed)
    elif direction == "right":
        move_drone_right(drone, dist, speed)
    elif direction == "rotateleft":
        rotate_drone_left(drone,dist)
    elif direction == "rotateright":
        rotate_drone_right(drone,dist)

# ///////////// UI Elements Updating Creating Etc \\\\\\\\\\\\\\\\

def mainUI():
    """ Create the Main UI """
    window = tk.Tk()
    window.title("Ollama Drone Program")
    window.geometry("1920x1080")
    window.configure(bg="gray")

    ollama_text_box = tk.Text(
        height=100,
        width=20,
        font="Ariel 12",
        state="disabled",
        bg="grey"
    )
    ollama_text_box.pack()

    return window, ollama_text_box

def update_Ollama_Text_Box(text_to_use:str, text_box):
    """ Update Ollama TextBox with Ollama Response"""
    oldText = text_box.get("1.0", tk.END)
    text_box.config(state="normal")
    text_box.delete("1.0", tk.END)
    text_box.insert(tk.END, f"{oldText}\n{text_to_use}")
    text_box.config(state="disabled")



def testFunc():
    while True:
        req = request_ollama(input("O:\t"))
        print(decypher_ollama_request(req))
testFunc()