import pyttsx3
from vosk import Model, KaldiRecognizer
import sounddevice as sd
import json
import queue
import time



model = Model(r"D:\vosk-model-small-en-us-0.15")

recong = KaldiRecognizer(model, 16000)

q = queue.Queue()

said = ""

framesd = []
def callback(indata, frames, time, status):

    q.put(bytes(indata))
    framesd.append(bytes(indata))






with sd.RawInputStream(

        samplerate=16000,
        blocksize=8000,
        dtype='int16',
        channels=1,
        callback=callback

):

    stop = True

    startTime = time.time()
    while stop:
        data = q.get()

        if recong.AcceptWaveform(data):
            result = json.loads(recong.Result())
            print(f"nigga you said {result["text"]}")
            said += result["text"]

        if time.time() - startTime >= 5:
            stop = False



if said == "beans":

    print("fuck you bitch")
engine = pyttsx3.init()

engine.runAndWait()
engine.say(said)

