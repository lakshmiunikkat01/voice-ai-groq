import pyttsx3
import threading

_engine_ref = {"engine": None}

def _speak_worker(text):
    engine = pyttsx3.init()
    _engine_ref["engine"] = engine
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    _engine_ref["engine"] = None

def speak(text):
    t = threading.Thread(target=_speak_worker, args=(text,))
    t.start()

def stop_speaking():
    engine = _engine_ref["engine"]
    if engine:
        engine.stop()
        _engine_ref["engine"] = None
