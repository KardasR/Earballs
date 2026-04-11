import moonshine_voice
import keyboard
import queue
import threading
import time

q = queue.Queue()

class Listener(moonshine_voice.TranscriptEventListener):
    def on_line_started(self, event):
        #print(f"Input received")
        pass
    
    def on_line_text_changed(self, event):
            pass
    
    def on_line_completed(self, event):
        q.put(event.line.text)
        #print(f"Line completed: {event.line.text}")
    
    def on_line_updated(self, event):
        #print(f"Line updated: {event.line.text}")
        pass

def printer():
    while True:
        text = q.get()
        print(f"Transcribed text: {text}")

# Entry point
if __name__ == "__main__":
    modelpath, modelarch = moonshine_voice.get_model_for_language("en")

    # We need the MICtranscriber for live transcription from the microphone.
    transcriber = moonshine_voice.MicTranscriber(model_path=modelpath, model_arch=modelarch)

    listener = Listener()
    transcriber.add_listener(listener)

    transcriber.start()

    print("Transcription started. Press 'q' to stop.")

    threading.Thread(target=printer, daemon=True).start()

    while True:
        if keyboard.is_pressed('q'):
            print("Stopping transcription...")
            transcriber.stop()
            break
        time.sleep(0.1)