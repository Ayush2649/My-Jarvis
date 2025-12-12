from Brain.AIBrain import ReplyBrain
from Body.Listen import MicExecution
from Body.Speak import Speak
from Features.Clap import Tester

print(">> Starting Jarvis... Please wait.")

def greet_user():
    Speak("Hello Sir")
    Speak("I'm Jarvis, I'm ready to assist you.")

def listen_and_reply():
    """Continuously listens to user's voice and replies."""
    while True:
        try:
            user_input = MicExecution()
            user_input = str(user_input).strip()

            if user_input:
                print(f">> You said: {user_input}")
                reply = ReplyBrain(user_input)
                Speak(reply)
        except Exception as e:
            print(f"[Error] Mic or Brain issue: {e}")
            Speak("Sorry sir, I didn't catch that.")

def detect_clap_loop():
    """Continuously listens for clap activation."""
    try:
        query = Tester()
        if "True-Mic" in query:
            print(">> Clap Detected! Activating Jarvis...")
            return True
        return False
    except Exception as e:
        print(f"[Error] Clap detection failed: {e}")
        return False

def main():
    # 1) Clap activation loop
    while True:
        activated = detect_clap_loop()
        if activated:
            break

    # 2) Greet user and start main voice assistant loop
    greet_user()
    listen_and_reply()

if __name__ == "__main__":
    main()
