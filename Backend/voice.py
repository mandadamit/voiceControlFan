import speech_recognition as sr
import requests
from word2number import w2n

API = "http://127.0.0.1:8000"

r = sr.Recognizer()
fix_map = {
    "for": "four",
    "to": "two",
    "too": "two",
    "won": "one",
    "do": "two",
    "tree": "three",
    "tin": "three",
    "two": "two",
}
while True: 
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source, timeout=5, phrase_time_limit=4)

    try: 
        command = r.recognize_google(audio).lower()
        print("You said:", command)

        if "fan on" in command or "turn on" in command or "on" in command:
            print("Calling FAN ON API...")
            response = requests.post(f"{API}/fan/on")
            print(response.json())
        
        elif "fan off" in command or "turn off" in command or "off" in command:
            print("Calling FAN OFF API...")
            response = requests.post(f"{API}/fan/off")
            print(response.json())
        
        elif "speed" in command:
            try:
                words = command.split()

                # number detect
                speed = None
                for w in words:
                    if w.isdigit():
                        speed = int(w)
                        break

                # agar digit nahi mila → word check
                if speed is None:
                    num_words = {
                        "one": 1, "two": 2, "three": 3,
                        "four": 4, "five": 5
                    }

                    for w in words:
                        if w in num_words:
                            speed = num_words[w]
                            break

                if speed is None:
                    print(" बोलो clearly: speed 1 to 5")
                    continue

                print("Detected Speed:", speed)

                response = requests.post(f"{API}/fan/speed/{speed}")
                print(response.json())

            except Exception as e:
                print("Error:", e)

    except Exception as e:
        print("Error:", e)