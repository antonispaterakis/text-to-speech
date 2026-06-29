# 🎙️ Text-to-Speech Web App

A fun, simple weekend project that spins up a modern text-to-speech web application using Python Flask and `pyttsx3`. 

Sometimes you just need your computer to say funny things out loud, or quickly generate an MP3 of a script. This project does exactly that with zero fuss.

## Features

- 🎤 **Multiple Voices** - Choose from available system voices
- ⚙️ **Adjustable Settings** - Control speech rate and volume
- 🔊 **Real-time Speaking** - Speak text immediately or generate MP3 files
- 💾 **Save Audio** - Download synthesized speech as MP3 files
- 🎨 **Modern UI** - Clean and intuitive web interface

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the Flask app:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Enter text, select voice, adjust settings, and click:
   - **Speak Now** - Play audio immediately
   - **Save as MP3** - Generate and download audio file

## API Endpoints

- `GET /api/voices` - Get list of available voices
- `POST /api/speak` - Speak text directly
- `POST /api/synthesize` - Generate and save MP3 file

## Requirements

- Python 3.7+
- Flask 2.3.0
- pyttsx3 2.90

## License

MIT
