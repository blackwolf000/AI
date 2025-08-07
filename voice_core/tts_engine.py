"""
Text-to-Speech Engine Module
============================
Handles text-to-speech conversion using various engines
"""

import logging
import os
from typing import Optional
from .voice_config import VoiceConfig

try:
    import pyttsx3
    PYTTSX3_AVAILABLE = True
except ImportError:
    PYTTSX3_AVAILABLE = False

try:
    from gtts import gTTS
    GTTS_AVAILABLE = True
except ImportError:
    GTTS_AVAILABLE = False

logger = logging.getLogger(__name__)

class TTSEngine:
    """Handles text-to-speech conversion"""
    
    def __init__(self, config: VoiceConfig):
        self.config = config
        self.engine = None
        self._setup_engine()
        
    def _setup_engine(self) -> None:
        """Setup the TTS engine based on configuration"""
        if self.config.tts_engine == "pyttsx3" and PYTTSX3_AVAILABLE:
            self._setup_pyttsx3()
        elif self.config.tts_engine == "gtts" and GTTS_AVAILABLE:
            self._setup_gtts()
        else:
            logger.warning(f"Configured TTS engine {self.config.tts_engine} not available")
            if PYTTSX3_AVAILABLE:
                self._setup_pyttsx3()
            else:
                logger.error("No TTS engine available")
    
    def _setup_pyttsx3(self) -> None:
        """Setup pyttsx3 engine"""
        try:
            self.engine = pyttsx3.init()
            
            # Set voice properties
            voices = self.engine.getProperty('voices')
            if self.config.voice_id and self.config.voice_id < len(voices):
                self.engine.setProperty('voice', voices[self.config.voice_id].id)
            
            self.engine.setProperty('rate', self.config.speech_rate)
            self.engine.setProperty('volume', self.config.volume)
            
            logger.info("pyttsx3 TTS engine initialized")
        except Exception as e:
            logger.error(f"Failed to initialize pyttsx3: {e}")
    
    def _setup_gtts(self) -> None:
        """Setup gTTS engine"""
        logger.info("gTTS engine configured")
    
    def speak_text(self, text: str, save_file: Optional[str] = None) -> bool:
        """
        Convert text to speech
        
        Args:
            text: Text to speak
            save_file: Optional filename to save audio
            
        Returns:
            True if successful
        """
        if not text:
            return False
            
        try:
            if self.config.tts_engine == "pyttsx3" and self.engine:
                return self._speak_pyttsx3(text, save_file)
            elif self.config.tts_engine == "gtts":
                return self._speak_gtts(text, save_file)
            else:
                logger.error("No TTS engine available")
                return False
                
        except Exception as e:
            logger.error(f"Error in text-to-speech: {e}")
            return False
    
    def _speak_pyttsx3(self, text: str, save_file: Optional[str] = None) -> bool:
        """Speak using pyttsx3"""
        try:
            if save_file:
                self.engine.save_to_file(text, save_file)
                self.engine.runAndWait()
            else:
                self.engine.say(text)
                self.engine.runAndWait()
            return True
        except Exception as e:
            logger.error(f"pyttsx3 error: {e}")
            return False
    
    def _speak_gtts(self, text: str, save_file: Optional[str] = None) -> bool:
        """Speak using gTTS"""
        try:
            tts = gTTS(text=text, lang=self.config.language[:2])
            
            if save_file:
                tts.save(save_file)
            else:
                # Play directly (would need additional audio playback)
                temp_file = os.path.join(self.config.audio_cache_dir, "temp_tts.mp3")
                tts.save(temp_file)
                # Note: Would need audio playback implementation
                logger.info(f"gTTS audio saved to {temp_file}")
            
            return True
        except Exception as e:
            logger.error(f"gTTS error: {e}")
            return False
    
    def get_available_voices(self) -> list:
        """Get list of available voices"""
        voices = []
        if self.engine:
            try:
                for voice in self.engine.getProperty('voices'):
                    voices.append({
                        'id': voice.id,
                        'name': voice.name,
                        'languages': [voice.languages[0]] if hasattr(voice, 'languages') else []
                    })
            except Exception as e:
                logger.error(f"Error getting voices: {e}")
        return voices
    
    def set_voice(self, voice_id: int) -> bool:
        """Set voice by ID"""
        if self.engine and voice_id < len(self.get_available_voices()):
            try:
                voices = self.engine.getProperty('voices')
                self.engine.setProperty('voice', voices[voice_id].id)
                return True
            except Exception as e:
                logger.error(f"Error setting voice: {e}")
        return False
    
    def stop_speaking(self) -> None:
        """Stop current speech"""
        if self.engine:
            try:
                self.engine.stop()
            except Exception as e:
                logger.error(f"Error stopping speech: {e}")
