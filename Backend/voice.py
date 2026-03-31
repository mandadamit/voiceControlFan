import speech_recognition as sr
import requests
from ai_brain import detect_intent

API = "http://127.0.0.1:8000"

r = sr.Recognizer()

fan_speed = 1
fan_on = False

while True:
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio).lower()
        print("You said:", command)

        result = detect_intent(command)
        print("AI Decision:", result)

        action = result.get("action")

        if action == "ON":
            response = requests.post(f"{API}/fan/on")
            fan_on = True
            fan_speed = 1
            print(response.json())

        elif action == "OFF":
            response = requests.post(f"{API}/fan/off")
            fan_on = False
            fan_speed = 0
            print(response.json())

        elif action == "SPEED_UP":
            if fan_on:
                fan_speed = min(fan_speed + 1, 5)
                response = requests.post(f"{API}/fan/speed/{fan_speed}")
                print(response.json())
            else:
                print("Fan is OFF, turn it ON first")

        elif action == "SLOW_DOWN":
            if fan_on:
                fan_speed = max(fan_speed - 1, 1)
                response = requests.post(f"{API}/fan/speed/{fan_speed}")
                print(response.json())
            else:
                print("Fan is OFF")

        elif action == "SET_SPEED":
            if fan_on:
                speed = result.get("value", 1)
                if 0 <= speed <= 5:
                    fan_speed = speed
                    response = requests.post(f"{API}/fan/speed/{speed}")
                    print(response.json())
                else:
                    print("Speed must be between 0–5")
            else:
                print("Fan is OFF")

        else:
            print("Didn't understand the command")

    except Exception as e:
        print("Error:", e)