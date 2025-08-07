#!/usr/bin/env python3
"""
Advanced AI Language Model with Voice Capabilities
==================================================
A comprehensive AI system with capabilities including:
- Multi-language text understanding and generation
- Coding and debugging assistance
- Cybersecurity guidance
- Content creation
- Learning support
- Real-time information retrieval
- Creative task completion
- Voice input/output (NEW)
"""

import os
import sys
import json
import logging
import argparse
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
from voice_core.voice_integration import VoiceIntegration

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('ai_system.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

class AdvancedAIModel:
    """Main AI Model class integrating all capabilities"""
    
    def __init__(self):
        """Initialize all AI components"""
        logger.info("Initializing Advanced AI Language Model...")
        
        # Initialize core components
        self.language_processor = LanguageProcessor()
        self.code_assistant = CodeAssistant()
        self.security_advisor = SecurityAdvisor()
        self.content_creator = ContentCreator()
        self.learning_tutor = LearningTutor()
        self.creative_generator = CreativeGenerator()
        self.web_search = WebSearch()
        
        # System information
        self.capabilities = {
            "language_processing": True,
            "code_assistance": True,
            "cybersecurity_guidance": True,
            "content_creation": True,
            "learning_support": True,
            "real_time_info": True,
            "creative_tasks": True
        }
        
        logger.info("AI Model initialization complete")
    
    def process_query(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Process a user query and determine the appropriate response
        
        Args:
            query (str): User's input query
            context (dict, optional): Additional context information
            
        Returns:
            dict: Response with answer and metadata
        """
        logger.info(f"Processing query: {query[:50]}...")
        
        # Analyze query intent
        intent = self.language_processor.analyze_intent(query)
        logger.debug(f"Detected intent: {intent}")
        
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
            # Route to appropriate module based on intent
            if intent == "code_assistance":
                result = self.code_assistant.process_query(query, context)
                response.update(result)
                
            elif intent == "cybersecurity":
                result = self.security_advisor.process_query(query, context)
                response.update(result)
                
            elif intent == "content_creation":
                result = self.content_creator.process_query(query, context)
                response.update(result)
                
            elif intent == "learning":
                result = self.learning_tutor.process_query(query, context)
                response.update(result)
                
            elif intent == "creative":
                result = self.creative_generator.process_query(query, context)
                response.update(result)
                
            elif intent == "real_time_info":
                result = self.web_search.process_query(query, context)
                response.update(result)
                
            else:  # Default to language processing
                result = self.language_processor.process_query(query, context)
                response.update(result)
                
        except Exception as e:
            logger.error(f"Error processing query: {str(e)}", exc_info=True)
            response["answer"] = f"Sorry, I encountered an error while processing your request: {str(e)}"
            response["confidence"] = 0.0
            
        return response
    
    def get_system_info(self) -> Dict[str, Any]:
        """Get information about the AI system"""
        return {
            "name": "Advanced AI Language Model",
            "version": "1.0.0",
            "capabilities": self.capabilities,
            "status": "operational",
            "timestamp": datetime.now().isoformat()
        }

def main():
    """Main entry point"""
    print("Initializing Advanced AI Language Model...")
    
    # Create AI model instance
    ai_model = AdvancedAIModel()
    
    # Display system info
    info = ai_model.get_system_info()
    print(f"\n{info['name']} v{info['version']}")
    print("=" * 50)
    print("Capabilities:")
    for capability, enabled in info['capabilities'].items():
        status = "✓" if enabled else "✗"
        print(f"  {status} {capability.replace('_', ' ').title()}")
    
    print("\nAI Model is ready. Type 'quit' to exit.")
    print("-" * 50)
    
    # Interactive loop
    while True:
        try:
            query = input("\nYou: ").strip()
            
            if query.lower() in ['quit', 'exit', 'bye']:
                print("AI: Goodbye! Have a great day!")
                break
                
            if not query:
                continue
                
            # Process query
            response = ai_model.process_query(query)
            
            # Display response
            print(f"\nAI: {response['answer']}")
            
            # Show confidence if low
            if response.get('confidence', 0) < 0.5:
                print(f"(Confidence: {response['confidence']:.2f} - This response might not be completely accurate)")
                
        except KeyboardInterrupt:
            print("\n\nAI: Goodbye! Have a great day!")
            break
        except Exception as e:
            logger.error(f"Error in main loop: {str(e)}", exc_info=True)
            print(f"AI: Sorry, I encountered an error: {str(e)}")

if __name__ == "__main__":
    main()
