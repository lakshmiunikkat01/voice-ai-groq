# Voice-Enabled AI Assistant (Groq + LLaMA)

This project is an end-to-end voice-based AI assistant that converts spoken input into intelligent spoken responses using modern large language models.

The system demonstrates a complete voice pipeline:
Speech-to-Text → LLM Inference → Text-to-Speech.

---

## Overview

The assistant allows a user to speak into a microphone, transcribes the speech into text, sends the text to a Groq-hosted LLaMA model for response generation, and then converts the response back into speech.

The project is designed as a clean, modular prototype that reflects real-world AI system design rather than a toy demo.

---

## System Architecture

1. User speaks through a microphone  
2. Whisper converts speech to text  
3. The text is sent to Groq’s LLaMA model  
4. The model generates a response  
5. The response is converted to speech using TTS  

---

## Tech Stack

- Python  
- Whisper (Speech-to-Text)  
- Groq API (LLaMA inference)  
- pyttsx3 (Text-to-Speech)  
- Streamlit (Web UI)  

---



