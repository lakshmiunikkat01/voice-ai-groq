import streamlit as st
import sounddevice as sd

from stt import speech_to_text
from llm import get_llm_response
from tts import speak, stop_speaking

st.set_page_config(page_title="Voice AI Assistant")
st.title("Voice-Enabled AI Assistant (Groq + LLaMA)")

DURATION = 5
SAMPLE_RATE = 44100

col1, col2 = st.columns(2)

with col1:
    speak_btn = st.button("Speak")

with col2:
    pause_btn = st.button("Pause")

if pause_btn:
    stop_speaking()
    st.stop()

if speak_btn:
    st.info("Recording... Speak now")

    sd.sleep(700)

    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16"
    )
    sd.wait()

    st.info("Transcribing speech...")
    user_text = speech_to_text(audio.flatten(), SAMPLE_RATE).strip()

    if len(user_text) < 3:
        st.warning("Could not capture speech clearly.")
        st.stop()

    st.write("You said:", user_text)

    st.info("Generating response...")
    response = get_llm_response(user_text)

    st.write("AI:", response)
    speak(response)
