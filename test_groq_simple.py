#!/usr/bin/env python3
"""
Simple test for Groq API integration
Tests error handling and configuration without requiring valid API key
"""

import sys
import os
sys.path.insert(0, '.')

from utils.ai_handler import AIHandler


def main():
    print("=" * 70)
    print("GROQ API INTEGRATION TEST")
    print("=" * 70 + "\n")
    
    # Test 1: Missing API key
    print("Test 1: Missing API Key Error Handling")
    print("-" * 70)
    try:
        old_key = os.environ.get("GROQ_API_KEY")
        if "GROQ_API_KEY" in os.environ:
            del os.environ["GROQ_API_KEY"]
        
        try:
            handler = AIHandler(api_key=None)
            print("✗ FAIL: Should have raised ValueError")
        except ValueError as e:
            print(f"✓ PASS: Correctly raised ValueError")
            print(f"  Message: {str(e)[:70]}...")
        finally:
            if old_key:
                os.environ["GROQ_API_KEY"] = old_key
    except Exception as e:
        print(f"✗ FAIL: {e}")
    
    # Test 2: Check model constants
    print("\nTest 2: Model Constants")
    print("-" * 70)
    try:
        print(f"✓ MODEL_VERSATILE: {AIHandler.MODEL_VERSATILE}")
        print(f"✓ MODEL_INSTANT: {AIHandler.MODEL_INSTANT}")
        print(f"✓ MODEL_GPT_OSS_120B: {AIHandler.MODEL_GPT_OSS_120B}")
        print(f"✓ MODEL_GPT_OSS_20B: {AIHandler.MODEL_GPT_OSS_20B}")
        print("✓ PASS: All model constants defined")
    except Exception as e:
        print(f"✗ FAIL: {e}")
    
    # Test 3: Check required methods
    print("\nTest 3: Required Methods")
    print("-" * 70)
    try:
        methods = [
            "_send_prompt",
            "generate_resume_summary",
            "generate_resume_content",
            "generate_cover_letter",
            "suggest_skills",
            "improve_content",
        ]
        
        all_present = True
        for method in methods:
            if hasattr(AIHandler, method):
                print(f"✓ {method}")
            else:
                print(f"✗ {method} MISSING")
                all_present = False
        
        if all_present:
            print("✓ PASS: All methods present")
        else:
            print("✗ FAIL: Some methods missing")
    except Exception as e:
        print(f"✗ FAIL: {e}")
    
    # Test 4: .env.example file
    print("\nTest 4: Configuration File (.env.example)")
    print("-" * 70)
    try:
        if os.path.exists(".env.example"):
            with open(".env.example", 'r') as f:
                content = f.read()
            
            if "GROQ_API_KEY" in content:
                print("✓ Contains GROQ_API_KEY")
                if "your_groq_api_key_here" in content:
                    print("✓ Has placeholder for user input")
                    print("✓ PASS: Configuration file properly set up")
                else:
                    print("⚠ Placeholder value might differ")
            else:
                print("✗ Missing GROQ_API_KEY in .env.example")
        else:
            print("✗ .env.example not found")
    except Exception as e:
        print(f"✗ FAIL: {e}")
    
    # Test 5: Groq library
    print("\nTest 5: Dependencies")
    print("-" * 70)
    try:
        from groq import Groq
        print(f"✓ groq library available")
        print("✓ PASS: All dependencies installed")
    except ImportError as e:
        print(f"✗ FAIL: {e}")
    
    print("\n" + "=" * 70)
    print("TESTS COMPLETE")
    print("=" * 70)
    print("\nTo test with actual API calls:")
    print("  1. Get API key from https://console.groq.com/")
    print("  2. Set: export GROQ_API_KEY='your_key_here'")
    print("  3. Run: python test_groq_integration.py")


if __name__ == '__main__':
    main()
