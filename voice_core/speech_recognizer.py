"""
Speech Recognizer Module
========================
Handles speech-to-text conversion using various engines
"""

import speech_recognition as sr
import logging
import time
from typing import Optional, Dict, Any
from .voice_config import VoiceConfig

logger = logging.getLogger(__name__)

class SpeechRecognizer:
    """Handles speech recognition and voice commands"""
    
    def __init__(self, config: VoiceConfig):
        self.config = config
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self._setup_microphone()
        
    def _setup_microphone(self) -> None:
        """Setup microphone with noise calibration"""
        try:
            with self.microphone as source:
                logger.info("Calibrating microphone for ambient noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=2)
                logger.info("Microphone calibration complete")
        except Exception as e:
            logger.error(f"Failed to setup microphone: {e}")
    
    def listen_for_speech(self, timeout: Optional[int] = None) -> Optional[str]:
        """
        Listen for speech and convert to text
        
        Args:
            timeout: Maximum time to wait for speech
            
        Returns:
            Recognized text or None if failed
        """
        try:
            with self.microphone as source:
                logger.info("Listening for speech...")
                
                # Listen for audio
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout or self.config.timeout,
                    phrase_time_limit=self.config.phrase_time_limit
                )
                
                # Recognize speech
                text = self._recognize_speech(audio)
                
                if text:
                    logger.info(f"Recognized speech: {text}")
                    return text.lower().strip()
                
        except sr.WaitTimeoutError:
            logger.warning("Listening timeout - no speech detected")
        except sr.RequestError as e:
            logger.error(f"Speech recognition error: {e}")
        except Exception as e:
            logger.error(f"Unexpected error during speech recognition: {e}")
        
        return None
    
    def _recognize_speech(self, audio: sr.AudioData) -> Optional[str]:
        """Recognize speech using configured engine"""
        try:
            if self.config.recognition_engine == "google":
                return self.recognizer.recognize_google(
                    audio,
                    language=self.config.language
                )
            elif self.config.recognition_engine == "sphinx":
                return self.recognizer.recognize_sphinx(audio)
            elif self.config.recognition_engine == "whisper":
                return self.recognizer.recognize_whisper(
                    audio,
                    language=self.config.language[:2]
                )
            else:
                logger.warning(f"Unknown recognition engine: {self.config.recognition_engine}")
                return None
                
        except sr.UnknownValueError:
            logger.warning("Speech recognition could not understand audio")
            return None
        except sr.RequestError as e:
            logger.error(f"Could not request results from speech recognition service: {e}")
            return None
    
    def listen_for_wake_word(self, wake_word: str) -> bool:
        """
        Listen for wake word activation
        
        Args:
            wake_word: The wake word to listen for
            
        Returns:
            True if wake word detected
        """
        text = self.listen_for_speech(timeout=3)
        if text and wake_word.lower() in text:
            logger.info(f"Wake word '{wake_word}' detected")
            return True
        return False
    
    def continuous_listening(self, callback: callable, wake_word: Optional[str] = None):
        """
        Continuously listen for speech
        
        Args:
            callback: Function to call with recognized text
            wake_word: Optional wake word to activate listening
        """
        logger.info("Starting continuous listening mode...")
        
        while True:
            try:
                if wake_word:
                    if not self.listen_for_wake_word(wake_word):
                        continue
                
                text = self.listen_for_speech()
                if text:
                    callback(text)
                    
            except KeyboardInterrupt:
                logger.info("Stopping continuous listening")
                break
            except Exception as e:
                logger.error(f"Error in continuous listening: {e}")
                time.sleep(1)
