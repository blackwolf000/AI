zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz#!/usr/bin/env python3
"""
Comprehensive Test Runner for Advanced AI Language Model
======================================================

This script provides a complete testing framework for all modules in the AI system.
"""

import sys
import os
import traceback
import subprocess
import importlib.util

# Add the current directory to the path so we can import ai_core
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def check_dependencies():
    """Check if required dependencies are available"""
    print("Checking dependencies...")
    
    required_modules = [
        'ai_core.language_processor',
        'ai_core.code_assistant',
        'ai_core.security_advisor',
        'ai_core.content_creator',
        'ai_core.learning_tutor',
        'ai_core.creative_generator',
        'ai_core.web_search'
    ]
    
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"  ✓ {module}")
        except ImportError as e:
            print(f"  ✗ {module}: {e}")
            missing_modules.append(module)
    
    if missing_modules:
        print(f"\nMissing modules: {', '.join(missing_modules)}")
        return False
    
    return True

def test_language_processor():
    """Test the language processor module"""
    print("\nTesting Language Processor...")
    try:
        from ai_core.language_processor import LanguageProcessor
        lp = LanguageProcessor()
        
        # Test intent analysis
        intent = lp.analyze_intent("Write a Python function to sort a list")
        print(f"  Intent analysis: {intent}")
        
        # Test query processing
        response = lp.process_query("Hello, how are you?")
        print(f"  Query processing: {response['answer'][:50]}...")
        print("  ✓ Language Processor test passed")
        return True
    except Exception as e:
        print(f"  ✗ Language Processor test failed: {e}")
        traceback.print_exc()
        return False

def test_code_assistant():
    """Test the code assistant module"""
    print("\nTesting Code Assistant...")
    try:
        from ai_core.code_assistant import CodeAssistant
        ca = CodeAssistant()
        
        # Test query processing
        response = ca.process_query("Write a Python function to sort a list")
        print(f"  Code generation: {response['answer'][:50]}...")
        print("  ✓ Code Assistant test passed")
        return True
    except Exception as e:
        print(f"  ✗ Code Assistant test failed: {e}")
        traceback.print_exc()
        return False

def test_security_advisor():
    """Test the security advisor module"""
    print("\nTesting Security Advisor...")
    try:
        from ai_core.security_advisor import SecurityAdvisor
        sa = SecurityAdvisor()
        
        # Test query processing
        response = sa.process_query("What is penetration testing?")
        print(f"  Security guidance: {response['answer'][:50]}...")
        print("  ✓ Security Advisor test passed")
        return True
    except Exception as e:
        print(f"  ✗ Security Advisor test failed: {e}")
        traceback.print_exc()
        return False

def test_content_creator():
    """Test the content creator module"""
    print("\nTesting Content Creator...")
    try:
        from ai_core.content_creator import ContentCreator
        cc = ContentCreator()
        
        # Test query processing
        response = cc.process_query("Write a blog about AI")
        print(f"  Content creation: {response['answer'][:50]}...")
        print("  ✓ Content Creator test passed")
        return True
    except Exception as e:
        print(f"  ✗ Content Creator test failed: {e}")
        traceback.print_exc()
        return False

def test_learning_tutor():
    """Test the learning tutor module"""
    print("\nTesting Learning Tutor...")
    try:
        from ai_core.learning_tutor import LearningTutor
        lt = LearningTutor()
        
        # Test query processing
        response = lt.process_query("Explain machine learning")
        print(f"  Learning support: {response['answer'][:50]}...")
        print("  ✓ Learning Tutor test passed")
        return True
    except Exception as e:
        print(f"  ✗ Learning Tutor test failed: {e}")
        traceback.print_exc()
        return False

def test_creative_generator():
    """Test the creative generator module"""
    print("\nTesting Creative Generator...")
    try:
        from ai_core.creative_generator import CreativeGenerator
        cg = CreativeGenerator()
        
        # Test query processing
        response = cg.process_query("Write a poem about technology")
        print(f"  Creative generation: {response['answer'][:50]}...")
        print("  ✓ Creative Generator test passed")
        return True
    except Exception as e:
        print(f"  ✗ Creative Generator test failed: {e}")
        traceback.print_exc()
        return False

def test_web_search():
    """Test the web search module"""
    print("\nTesting Web Search...")
    try:
        from ai_core.web_search import WebSearch
        ws = WebSearch()
        
        # Test query processing
        response = ws.process_query("What's the latest news?")
        print(f"  Web search: {response['answer'][:50]}...")
        print("  ✓ Web Search test passed")
        return True
    except Exception as e:
        print(f"  ✗ Web Search test failed: {e}")
        traceback.print_exc()
        return False

def test_django_backend():
    """Test Django backend functionality"""
    print("\nTesting Django Backend...")
    try:
        # Test Django settings
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ai_backend.ai_backend.settings')
        
        # Check if Django is properly configured
        import django
        django.setup()
        
        # Test API models
        from api.models import AIModel, Conversation, Message
        print("  ✓ Django models imported successfully")
        
        # Test API views
        from api.views import chat_view, health_check
        print("  ✓ Django views imported successfully")
        
        # Test serializers
        from api.serializers import AIModelSerializer, ConversationSerializer
        print("  ✓ Django serializers imported successfully")
        
        print("  ✓ Django Backend test passed")
        return True
    except Exception as e:
        print(f"  ✗ Django Backend test failed: {e}")
        traceback.print_exc()
        return False

def run_all_tests():
    """Run all tests and return results"""
    tests = [
        ("Dependencies Check", check_dependencies),
        ("Language Processor", test_language_processor),
        ("Code Assistant", test_code_assistant),
        ("Security Advisor", test_security_advisor),
        ("Content Creator", test_content_creator),
        ("Learning Tutor", test_learning_tutor),
        ("Creative Generator", test_creative_generator),
        ("Web Search", test_web_search),
        ("Django Backend", test_django_backend)
    ]
    
    results = []
    passed = 0
    failed = 0
    
    print("Advanced AI Language Model - Comprehensive Test Suite")
    print("=" * 60)
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
            if result:
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"\n✗ {test_name} crashed: {e}")
            results.append((
