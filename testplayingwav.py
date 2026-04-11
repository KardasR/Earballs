import moonshine_voice
from IPython.display import Audio

modelpath, modelarch = moonshine_voice.get_model_for_language("en")

try:
    transcriber = moonshine_voice.Transcriber(model_path=modelpath, model_arch=modelarch)
except Exception as e:
    print(f"Error initializing Transcriber: {e}")

try:
    audiodata, samplerate = moonshine_voice.load_wav_file("beckett.wav")
except Exception as e:
    print(f"Error loading audio file: {e}")

try:
    transcription = transcriber.transcribe_without_streaming(audiodata)
except Exception as e:
    print(f"Error during transcription: {e}")

for line in transcription.lines:
    print(line)

Audio("beckett.wav", rate=samplerate)