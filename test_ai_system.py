#!/usr/bin/env python3
"""
Test Script for Advanced AI Language Model
=========================================

This script tests the functionality of all modules in the AI system.
"""

import sys
import os

# Add the current directory to the path so we can import ai_core
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_language_processor():
    """Test the language processor module"""
    print("Testing Language Processor...")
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
        assert True
    except Exception as e:
        print(f"  ✗ Language Processor test failed: {e}")
        assert False

def test_code_assistant():
    """Test the code assistant module"""
    print("Testing Code Assistant...")
    try:
        from ai_core.code_assistant import CodeAssistant
        ca = CodeAssistant()
        
        # Test query processing
        response = ca.process_query("Write a Python function to sort a list")
        print(f"  Code generation: {response['answer'][:50]}...")
        print("  ✓ Code Assistant test passed")
        assert True
    except Exception as e:
        print(f"  ✗ Code Assistant test failed: {e}")
        assert False

def test_security_advisor():
    """Test the security advisor module"""
    print("Testing Security Advisor...")
    try:
        from ai_core.security_advisor import SecurityAdvisor
        sa = SecurityAdvisor()
        
        # Test query processing
        response = sa.process_query("What is penetration testing?")
        print(f"  Security guidance: {response['answer'][:50]}...")
        print("  ✓ Security Advisor test passed")
        assert True
    except Exception as e:
        print(f"  ✗ Security Advisor test failed: {e}")
        assert False

def test_content_creator():
    """Test the content creator module"""
    print("Testing Content Creator...")
    try:
        from ai_core.content_creator import ContentCreator
        cc = ContentCreator()
        
        # Test query processing
        response = cc.process_query("Write a blog about AI")
        print(f"  Content creation: {response['answer'][:50]}...")
        print("  ✓ Content Creator test passed")
        assert True
    except Exception as e:
        print(f"  ✗ Content Creator test failed: {e}")
        assert False

def test_learning_tutor():
    """Test the learning tutor module"""
    print("Testing Learning Tutor...")
    try:
        from ai_core.learning_tutor import LearningTutor
        lt = LearningTutor()
        
        # Test query processing
        response = lt.process_query("Explain machine learning")
        print(f"  Learning support: {response['answer'][:50]}...")
        print("  ✓ Learning Tutor test passed")
        assert True
    except Exception as e:
        print(f"  ✗ Learning Tutor test failed: {e}")
        assert False

def test_creative_generator():
    """Test the creative generator module"""
    print("Testing Creative Generator...")
    try:
        from ai_core.creative_generator import CreativeGenerator
        cg = CreativeGenerator()
        
        # Test query processing
        response = cg.process_query("Write a poem about technology")
        print(f"  Creative generation: {response['answer'][:50]}...")
        print("  ✓ Creative Generator test passed")
        assert True
    except Exception as e:
        print(f"  ✗ Creative Generator test failed: {e}")
        assert False

def test_web_search():
    """Test the web search module"""
    print("Testing Web Search...")
    try:
        from ai_core.web_search import WebSearch
        ws = WebSearch()
        
        # Test query processing
        response = ws.process_query("What's the latest news?")
        print(f"  Web search: {response['answer'][:50]}...")
        print("  ✓ Web Search test passed")
        assert True
    except Exception as e:
        print(f"  ✗ Web Search test failed: {e}")
        assert False

def main():
    """Main test function"""
    print("Advanced AI Language Model - System Test")
    print("=" * 50)
    
if __name__ == "__main__":
    main()
