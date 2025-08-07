#!/usr/bin/env python3
"""
Simple Test Runner for AI Language Model
======================================
"""

import sys
import os
import traceback

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def run_test(test_name, test_func):
    """Run a single test and return result"""
    try:
        result = test_func()
        if result:
            print(f"  ✓ {test_name} - PASSED")
            return True
        else:
            print(f"  ✗ {test_name} - FAILED")
            return False
    except Exception as e:
        print(f"  ✗ {test_name} - ERROR: {e}")
        return False

def test_language_processor():
    """Test language processor"""
    try:
        from ai_core.language_processor import LanguageProcessor
        lp = LanguageProcessor()
        intent = lp.analyze_intent("Write a Python function")
        return intent is not None
    except:
        return False

def test_code_assistant():
    """Test code assistant"""
    try:
        from ai_core.code_assistant import CodeAssistant
        ca = CodeAssistant()
        response = ca.process_query("Write a Python function")
        return response is not None
    except:
        return False

def test_security_advisor():
    """Test security advisor"""
    try:
        from ai_core.security_advisor import SecurityAdvisor
        sa = SecurityAdvisor()
        response = sa.process_query("What is security?")
        return response is not None
    except:
        return False

def test_content_creator():
    """Test content creator"""
    try:
        from ai_core.content_creator import ContentCreator
        cc = ContentCreator()
        response = cc.process_query("Write a blog")
        return response is not None
    except:
        return False

def test_learning_tutor():
    """Test learning tutor"""
    try:
        from ai_core.learning_tutor import LearningTutor
        lt = LearningTutor()
        response = lt.process_query("Explain AI")
        return response is not None
    except:
        return False

def test_creative_generator():
    """Test creative generator"""
    try:
        from ai_core.creative_generator import CreativeGenerator
        cg = CreativeGenerator()
        response = cg.process_query("Write a poem")
        return response is not None
    except:
        return False

def test_web_search():
    """Test web search"""
    try:
        from ai_core.web_search import WebSearch
        ws = WebSearch()
        response = ws.process_query("Latest news")
        return response is not None
    except:
        return False

def main():
    """Run all tests"""
    print("AI Language Model - Test Suite")
    print("=" * 40)
    
    tests = [
        ("Language Processor", test_language_processor),
        ("Code Assistant", test_code_assistant),
        ("Security Advisor", test_security_advisor),
        ("Content Creator", test_content_creator),
        ("Learning Tutor", test_learning_tutor),
        ("Creative Generator", test_creative_generator),
        ("Web Search", test_web_search)
    ]
    
    passed = 0
    failed = 0
    
    for test_name, test_func in tests:
        if run_test(test_name, test_func):
            passed += 1
        else:
            failed += 1
    
    print("\n" + "=" * 40)
    print(f"Results: {passed} passed, {failed} failed")
    
    if failed == 0:
        print("🎉 All tests passed!")
    else:
        print(f"❌ {failed} tests failed")
    
    return failed == 0

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
