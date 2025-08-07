#!/usr/bin/env python3
"""
Comprehensive Voice System Testing Suite
Tests all voice features including speech recognition, TTS, and integration
"""

import unittest
import os
import sys
import tempfile
import logging
from unittest.mock import patch, MagicMock
from typing import Optional

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import voice modules
from voice_core.voice_config import VoiceConfig
from voice_core.speech_recognizer import SpeechRecognizer
from voice_core.tts_engine import TTSEngine
from voice_core.audio_manager import AudioManager
from voice_core.voice_integration import VoiceIntegration

# Configure logging for tests
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TestVoiceConfig(unittest.TestCase):
    """Test voice configuration settings"""
    
    def setUp(self):
        self.config = VoiceConfig()
    
    def test_default_settings(self):
        """Test default configuration values"""
        self.assertEqual(self.config.sample_rate, 16000)
        self.assertEqual(self.config.recognition_engine, "google")
        self.assertEqual(self.config.language, "en-US")
        self.assertEqual(self.config.tts_engine, "pyttsx3")
        self.assertEqual(self.config.wake_word, "hey ai")
    
    def test_config_to_dict(self):
        """Test configuration dictionary conversion"""
        config_dict = self.config.to_dict()
        self.assertIn("audio", config_dict)
        self.assertIn("recognition", config_dict)
        self.assertIn("tts", config_dict)
        self.assertIn("wake_word", config_dict)

class TestTTSEngine(unittest.TestCase):
    """Test text-to-speech functionality"""
    
    def setUp(self):
        self.config = VoiceConfig()
        self.tts = TTSEngine(self.config)
    
    def test_tts_initialization(self):
        """Test TTS engine initialization"""
        self.assertIsNotNone(self.tts.config)
        self.assertIsNotNone(self.tts.engine)
    
    def test_speak_text(self):
        """Test text-to-speech conversion"""
        # Test with mock to avoid actual speech
        with patch.object(self.tts, '_speak_pyttsx3') as mock_speak:
            mock_speak.return_value = True
            result = self.tts.speak_text("Hello world")
            self.assertTrue(result)
    
    def test_get_available_voices(self):
        """Test voice enumeration"""
        voices = self.tts.get_available_voices()
        self.assertIsInstance(voices, list)
    
    def test_set_voice(self):
        """Test voice selection"""
        voices = self.tts.get_available_voices()
        if voices:
            result = self.tts.set_voice(0)
            self.assertTrue(result)

class TestVoiceIntegration(unittest.TestCase):
    """Test voice system integration"""
    
    def setUp(self):
        self.config = VoiceConfig()
        self.integration = VoiceIntegration(self.config)
    
    def test_voice_capabilities(self):
        """Test voice capability reporting"""
        capabilities = self.integration.get_voice_capabilities()
        self.assertTrue(capabilities["speech_recognition"])
        self.assertTrue(capabilities["text_to_speech"])
        self.assertTrue(capabilities["voice_commands"])
    
    def test_enable_voice_mode(self):
        """Test voice mode activation"""
        result = self.integration.enable_voice_mode()
        self.assertTrue(result)

class TestAudioManager(unittest.TestCase):
    """Test audio management functionality"""
    
    def setUp(self):
        self.config = VoiceConfig()
        self.audio_manager = AudioManager(self.config)
    
    def test_list_audio_devices(self):
        """Test audio device enumeration"""
        devices = self.audio_manager.list_audio_devices()
        self.assertIsInstance(devices, list)
    
    def test_save_audio(self):
        """Test audio file saving"""
        with tempfile.TemporaryDirectory() as temp_dir:
            self.config.audio_cache_dir = temp_dir
            audio_data = b'test audio data'
            filepath = self.audio_manager.save_audio(audio_data, "test.wav")
            self.assertTrue(os.path.exists(filepath))

class TestSpeechRecognizer(unittest.TestCase):
    """Test speech recognition functionality"""
    
    def setUp(self):
        self.config = VoiceConfig()
        self.recognizer = SpeechRecognizer(self.config)
    
    def test_initialization(self):
        """Test speech recognizer initialization"""
        self.assertIsNotNone(self.recognizer.recognizer)
        self.assertIsNotNone(self.recognizer.microphone)
    
    def test_wake_word_detection(self):
        """Test wake word detection"""
        # Mock the listen_for_speech method
        with patch.object(self.recognizer, 'listen_for_speech') as mock_listen:
            mock_listen.return_value = "hey ai what is the weather"
            result = self.recognizer.listen_for_wake_word("hey ai")
            self.assertTrue(result)

def run_comprehensive_tests():
    """Run all voice system tests"""
    print("=" * 60)
    print("COMPREHENSIVE VOICE SYSTEM TESTING")
    print("=" * 60)
    
    # Create test suite
    test_suite = unittest.TestSuite()
    
    # Add test cases
    test_suite.addTest(unittest.makeSuite(TestVoiceConfig))
    test_suite.addTest(unittest.makeSuite(TestTTSEngine))
    test_suite.addTest(unittest.makeSuite(TestVoiceIntegration))
    test_suite.addTest(unittest.makeSuite(TestAudioManager))
    test_suite.addTest(unittest.makeSuite(TestSpeechRecognizer))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # Print summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.failures:
        print("\nFAILURES:")
        for test, traceback in result.failures:
            print(f"- {test}: {traceback}")
    
    if result.errors:
        print("\nERRORS:")
        for test, traceback in result.errors:
            print(f"- {test}: {traceback}")
    
    return result.wasSuccessful()

if __name__ == "__main__":
    success = run_comprehensive_tests()
    sys.exit(0 if success else 1)
