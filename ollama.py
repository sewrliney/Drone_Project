from codrone_edu.drone import *
import threading
import requests
import keyboard
from time import sleep  # You forgot to import this

ollama_version = "codrone_v5"

def check_input():
    while True:
        sleep(0.1)
        if keyboard.is_pressed('esc'):

            exit()

def request_ollama(prompt, model=ollama_version):

    url = "http://localhost:11434/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }
    response = requests.post(url, json=payload)

    return response.json()["response"]

def decypher_ollama_request(ollama_request:str):
    ollama_request = ollama_request.strip()
    print(ollama_request)
    a = ""
    for char in ollama_request:


def main():
    while True:
        req = request_ollama(input("O:\t"))
        decypher_ollama_request(req)

# Start both threads
threading.Thread(target=check_input, daemon=True).start()
threading.Thread(target=main, daemon=True).start()

# Keep main thread alive
while True:
    sleep(1)
