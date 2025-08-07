"""
Voice Configuration Module
==========================
Configuration settings for voice and audio processing
"""

import os
from typing import Dict, Any

class VoiceConfig:
    """Configuration class for voice processing settings"""
    
    def __init__(self):
        # Audio settings
        self.sample_rate = 16000  # Hz
        self.chunk_size = 1024
        self.channels = 1  # Mono
        self.format = "int16"
        
        # Speech recognition settings
        self.recognition_engine = "google"  # google, sphinx, whisper
        self.language = "en-US"
        self.timeout = 5  # seconds
        self.phrase_time_limit = 10  # seconds
        
        # TTS settings
        self.tts_engine = "pyttsx3"  # pyttsx3, gtts
        self.voice_id = None  # Use system default
        self.speech_rate = 200  # words per minute
        self.volume = 0.9  # 0.0 to 1.0
        
        # Wake word settings
        self.wake_word = "hey ai"
        self.wake_word_sensitivity = 0.5
        
        # File paths
        self.audio_cache_dir = "voice_cache"
        self.log_audio = False
        
    def to_dict(self) -> Dict[str, Any]:
        """Convert config to dictionary"""
        return {
            "audio": {
                "sample_rate": self.sample_rate,
                "chunk_size": self.chunk_size,
                "channels": self.channels,
                "format": self.format
            },
            "recognition": {
                "engine": self.recognition_engine,
                "language": self.language,
                "timeout": self.timeout,
                "phrase_time_limit": self.phrase_time_limit
            },
            "tts": {
                "engine": self.tts_engine,
                "voice_id": self.voice_id,
                "speech_rate": self.speech_rate,
                "volume": self.volume
            },
            "wake_word": {
                "word": self.wake_word,
                "sensitivity": self.wake_word_sensitivity
            }
        }
