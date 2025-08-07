"""
Voice Core Module for AI System
==============================
Provides voice and audio processing capabilities including:
- Speech-to-text (listening)
- Text-to-speech (voice output)
- Audio processing and management
- Voice command recognition
"""

from .speech_recognizer import SpeechRecognizer
from .tts_engine import TTSEngine
from .audio_manager import AudioManager
from .voice_config import VoiceConfig

__version__ = "1.0.0"
__all__ = ["SpeechRecognizer", "TTSEngine", "AudioManager", "VoiceConfig"]
