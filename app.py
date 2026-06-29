from flask import Flask, render_template, request, jsonify, send_file
from gtts import gTTS
import os
from pathlib import Path
from io import BytesIO

app = Flask(__name__)

# Create output directory for audio files
output_dir = Path('static/audio')
output_dir.mkdir(parents=True, exist_ok=True)

# Available voices/languages (BCP-47 locales)
LANGUAGES = {
    'el-GR': 'Greek (Greece)',
    'en-US': 'English (US)',
    'en-GB': 'English (UK)',
    'es-ES': 'Spanish (Spain)',
    'fr-FR': 'French (France)',
    'de-DE': 'German (Germany)',
    'it-IT': 'Italian (Italy)',
    'pt-PT': 'Portuguese (Portugal)',
    'ru-RU': 'Russian (Russia)',
    'ja-JP': 'Japanese (Japan)',
    'ko-KR': 'Korean (Korea)',
    'zh-CN': 'Chinese (Simplified)',
    'ar-SA': 'Arabic (Saudi Arabia)',
    'hi-IN': 'Hindi (India)',
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/voices', methods=['GET'])
def get_voices():
    """Get available languages"""
    try:
        voices = []
        for lang_code, lang_name in LANGUAGES.items():
            voices.append({
                'id': lang_code,
                'name': lang_name,
                'languages': [lang_code]
            })
        return jsonify(voices)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/synthesize', methods=['POST'])
def synthesize():
    """Synthesize text to speech. Prefer Google Cloud TTS if available; fall back to gTTS."""
    try:
        data = request.json
        text = data.get('text', '')
        lang = data.get('voice_id', 'el-GR')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        # Generate unique filename
        import hashlib
        filename = hashlib.md5(f"{text}{lang}".encode()).hexdigest() + '.mp3'
        filepath = output_dir / filename
        
        # If file exists, return immediately
        if filepath.exists():
            return jsonify({
                'success': True,
                'audio_url': f'/static/audio/{filename}',
                'filename': filename
            })
        
        # Try Google Cloud Text-to-Speech if available
        try:
            from google.cloud import texttospeech
            client = texttospeech.TextToSpeechClient()
            synthesis_input = texttospeech.SynthesisInput(text=text)
            voice_params = texttospeech.VoiceSelectionParams(
                language_code=lang,
                ssml_gender=texttospeech.SsmlVoiceGender.MALE
            )
            audio_config = texttospeech.AudioConfig(audio_encoding=texttospeech.AudioEncoding.MP3)
            response = client.synthesize_speech(input=synthesis_input, voice=voice_params, audio_config=audio_config)
            with open(filepath, 'wb') as out:
                out.write(response.audio_content)
        except Exception as e:
            # Fallback to gTTS (uses short language code like 'el')
            try:
                gtts_lang = lang.split('-')[0]
                tts = gTTS(text=text, lang=gtts_lang, slow=False)
                tts.save(str(filepath))
            except Exception as e2:
                return jsonify({'error': f'Google TTS error: {e}; gTTS fallback error: {e2}'}), 500
        
        return jsonify({
            'success': True,
            'audio_url': f'/static/audio/{filename}',
            'filename': filename
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/speak', methods=['POST'])
def speak():
    """Generate speech (same as synthesize for gTTS)"""
    return synthesize()

@app.route('/api/ready', methods=['GET'])
def ready():
    return jsonify({'ready': True})

if __name__ == '__main__':
    app.run(debug=True, port=5001)
