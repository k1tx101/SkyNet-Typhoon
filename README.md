# Typhoon Agent (Refactored)

Modular voice assistant with web search + LLM response, split into clear components.

## Structure
```
typhoon-agent-refactor/
├─ .env.example
├─ main.py
├─ requirements.txt
├─ README.md
└─ tools/
   ├─ __init__.py
   ├─ config.py
   ├─ keywords.py
   ├─ llm_client.py
   ├─ nlp.py
   ├─ speech.py
   └─ web_search.py
```

> ⚠️ **Security note:** The API keys in your original snippet are now removed.  
> Create a `.env` (copy from `.env.example`) and **rotate** your leaked keys immediately.

## Quickstart
1. Create and activate a virtual environment (recommended).
2. Install deps:
   ```bash
   pip install -r requirements.txt
   ```
3. Create `.env` from template:
   ```bash
   cp .env.example .env
   # fill in the values
   ```
4. Ensure you have **ffmpeg** for audio playback (`ffplay`) and **PyAudio** (platform-specific build may be needed).
5. Run:
   ```bash
   python main.py
   ```

## Notes
- Speech-to-Text uses Google via `SpeechRecognition` (online). For offline STT, consider `vosk`.
- TTS uses `gTTS` (online). For offline TTS, consider `coqui-tts` or `pyttsx3`.
- Web search uses Google Custom Search API. You can swap `web_search.py` later to any provider.
