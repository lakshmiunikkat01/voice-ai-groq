import whisper
import numpy as np

model = whisper.load_model("base")

def speech_to_text(audio, sample_rate):
    audio = audio.astype(np.float32) / 32768.0
    result = model.transcribe(audio, fp16=False)
    return result["text"]
