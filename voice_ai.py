#!/usr/bin/env python3
"""
Voice-Enabled AI System
Advanced AI system with voice input/output capabilities
"""

import logging
import sys
import time
from typing import Dict, Any, Optional
from datetime import datetime

# Import core modules
from ai_core.language_processor import LanguageProcessor
from ai_core.code_assistant import CodeAssistant
from ai_core.security_advisor import SecurityAdvisor
from ai_core.content_creator import ContentCreator
from ai_core.learning_tutor import LearningTutor
from ai_core.creative_generator import CreativeGenerator
from ai_core.web_search import WebSearch

# Import voice modules
from voice_core.voice_config import VoiceConfig
from voice_core.speech_recognizer import SpeechRecognizer
from voice_core.tts_engine import TTSEngine

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('voice_ai_system.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

class VoiceEnabledAI:
    """AI system with voice capabilities"""
    
    def __init__(self):
        """Initialize AI with voice features"""
        logger.info("Initializing Voice-Enabled AI System...")
        
        # Initialize voice configuration
        self.voice_config = VoiceConfig()
        
        # Initialize voice components
        self.speech_recognizer = SpeechRecognizer(self.voice_config)
        self.tts_engine = TTSEngine(self.voice_config)
        
        # Initialize core AI components
        self.language_processor = LanguageProcessor()
        self.code_assistant = CodeAssistant()
        self.security_advisor = SecurityAdvisor()
        self.content_creator = ContentCreator()
        self.learning_tutor = LearningTutor()
        self.creative_generator = CreativeGenerator()
        self.web_search = WebSearch()
        
        # System capabilities
        self.capabilities = {
            "language_processing": True,
            "code_assistance": True,
            "cybersecurity_guidance": True,
            "content_creation": True,
            "learning_support": True,
            "real_time_info": True,
            "creative_tasks": True,
            "voice_input": True,
            "voice_output": True
        }
        
        logger.info("Voice-Enabled AI System initialized")
    
    def speak(self, text: str) -> None:
        """Speak text using TTS"""
        print(f"AI: {text}")
        self.tts_engine.speak_text(text)
    
    def listen(self) -> Optional[str]:
        """Listen for voice input"""
        return self.speech_recognizer.listen_for_speech()
    
    def process_query(self, query: str) -> Dict[str, Any]:
        """Process user query"""
        logger.info(f"Processing query: {query[:50]}...")
        
        # Analyze intent
        intent = self.language_processor.analyze_intent(query)
        
        # Initialize response
        response = {
            "query": query,
            "intent": intent,
            "timestamp": datetime.now().isoformat(),
            "confidence": 0.0,
            "answer": "",
            "sources": [],
            "metadata": {}
        }
        
        try:
            # Route to appropriate module
            if intent == "code_assistance":
                result = self.code_assistant.process_query(query, {})
            elif intent == "cybersecurity":
                result = self.security_advisor.process_query(query, {})
            elif intent == "content_creation":
                result = self.content_creator.process_query(query, {})
            elif intent == "learning":
                result = self.learning_tutor.process_query(query, {})
            elif intent == "creative":
                result = self.creative_generator.process_query(query, {})
            elif intent == "real_time_info":
                result = self.web_search.process_query(query, {})
            else:
                result = self.language_processor.process_query(query, {})
            
            response.update(result)
            
        except Exception as e:
            logger.error(f"Error processing query: {e}")
            response["answer"] = f"Sorry, I encountered an error: {str(e)}"
            response["confidence"] = 0.0
        
        return response
    
    def run_voice_mode(self):
        """Run AI in voice mode"""
        print("\n" + "="*60)
        print("VOICE MODE ACTIVATED")
        print("="*60)
        print("Speak your questions or say 'quit' to exit")
        print("Say 'hey ai' to activate listening")
        print("-"*60)
        
        self.speak("Hello! I'm now in voice mode. How can I help you?")
        
        while True:
            try:
                # Listen for wake word or direct speech
                print("\nListening...")
                text = self.listen()
                
                if not text:
                    continue
                
                print(f"You said: {text}")
                
                # Check for exit commands
                if any(word in text.lower() for word in ['quit', 'exit', 'bye', 'goodbye']):
                    self.speak("Goodbye! Have a great day!")
                    break
                
                # Process the query
                response = self.process_query(text)
                
                # Speak the response
                self.speak(response['answer'])
                
                # Brief pause
                time.sleep(0.5)
                
            except KeyboardInterrupt:
                self.speak("Goodbye! Have a great day!")
                break
            except Exception as e:
                logger.error(f"Error in voice mode: {e}")
                self.speak("Sorry, I encountered an error. Please try again.")
    
    def run_text_mode(self):
        """Run AI in text mode"""
        print("\n" + "="*60)
        print("TEXT MODE")
        print("="*60)
        print("Type your questions or 'quit' to exit")
        print("-"*60)
        
        while True:
            try:
                query = input("\nYou: ").strip()
                
                if query.lower() in ['quit', 'exit', 'bye']:
                    self.speak("Goodbye! Have a great day!")
                    break
                
                if not query:
                    continue
                
                response = self.process_query(query)
                self.speak(response['answer'])
                
            except KeyboardInterrupt:
                self.speak("Goodbye! Have a great day!")
                break
            except Exception as e:
                logger.error(f"Error in text mode: {e}")
                self.speak("Sorry, I encountered an error. Please try again.")

def main():
    """Main entry point"""
    print("Voice-Enabled AI System")
    print("="*50)
    
    # Create AI instance
    ai = VoiceEnabledAI()
    
    # Display capabilities
    print("\nCapabilities:")
    for capability, enabled in ai.capabilities.items():
        status = "✓" if enabled else "✗"
        print(f"  {status} {capability.replace('_', ' ').title()}")
    
    # Choose mode
    print("\nChoose interaction mode:")
    print("1. Voice Mode (speak to AI)")
    print("2. Text Mode (type to AI)")
    
    while True:
        choice = input("\nEnter choice (1 or 2): ").strip()
        if choice == "1":
            ai.run_voice_mode()
            break
        elif choice == "2":
            ai.run_text_mode()
            break
        else:
            print("Please enter 1 or 2")

if __name__ == "__main__":
    main()
