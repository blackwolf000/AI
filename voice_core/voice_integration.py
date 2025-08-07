"""
Voice Integration Module
========================
Integrates voice features with the existing AI system
"""

import logging
from typing import Optional, Dict, Any
from .voice_config import VoiceConfig
from .speech_recognizer import SpeechRecognizer
from .tts_engine import TTSEngine

logger = logging.getLogger(__name__)

class VoiceIntegration:
    """Integrates voice features with the AI system"""
    
    def __init__(self, config: VoiceConfig):
        self.config = config
        self.speech_recognizer = SpeechRecognizer(config)
        self.tts_engine = TTSEngine(config)
        
    def enable_voice_mode(self) -> bool:
        """Enable voice mode for the AI system"""
        try:
            logger.info("Enabling voice mode...")
            return True
        except Exception as e:
            logger.error(f"Error enabling voice mode: {e}")
            return False
    
    def process_voice_query(self, text: str) -> Dict[str, Any]:
        """Process a voice query"""
        return {
            "query": text,
            "voice_mode": True,
            "processed": True
        }
    
    def get_voice_capabilities(self) -> Dict[str, Any]:
        """Get voice capabilities"""
        return {
            "speech_recognition": True,
            "text_to_speech": True,
            "voice_commands": True,
            "wake_word": True
        }
