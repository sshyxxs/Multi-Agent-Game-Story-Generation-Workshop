#!/usr/bin/env python3
"""
Test script for DeepSeek API integration.
"""

import os
import sys
from utils.config import Config
from utils.llm_client import LLMClient


def test_configuration():
    """Test the configuration system."""
    print("🔧 Testing configuration...")
    print("-" * 50)
    
    # Validate configuration
    if not Config.validate_config():
        print("❌ Configuration validation failed")
        return False
    
    print("✅ Configuration validated successfully")
    return True


def test_api_connection():
    """Test connection to DeepSeek API."""
    print("\n🔌 Testing API connection...")
    print("-" * 50)
    
    try:
        # Get DeepSeek configuration
        config = Config.get_deepseek_config()
        provider = "deepseek"
        
        # Test connection
        success = LLMClient.test_connection(provider, config)
        
        if success:
            print("✅ API connection test passed")
            return True
        else:
            print("❌ API connection test failed")
            return False
            
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
        print("\n💡 Please update your .env file with your DeepSeek API key:")
        print("   1. Get API key from https://platform.deepseek.com/")
        print("   2. Edit .env file and replace 'your_deepseek_api_key_here'")
        print("   3. Run this test again")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False


def test_single_agent():
    """Test a single agent with DeepSeek API."""
    print("\n🤖 Testing single agent execution...")
    print("-" * 50)
    
    from agents.world_builder import WorldBuilder
    
    try:
        # Create a world builder agent
        print("Creating World Builder agent...")
        agent = WorldBuilder(verbose=True)
        
        # Test a simple task
        task = "Create a world setting for a cyberpunk + xianxia (修仙) game"
        print(f"\nTask: {task}")
        
        print("\nGenerating response (this may take a moment)...")
        response = agent.create_world_setting("cyberpunk + xianxia", "high-tech, cultivation, urban fantasy")
        
        print("\n" + "=" * 60)
        print("RESPONSE:")
        print("=" * 60)
        print(response[:500] + "..." if len(response) > 500 else response)
        print("=" * 60)
        
        print(f"\n✅ Response generated successfully ({len(response)} characters)")
        return True
        
    except Exception as e:
        print(f"❌ Agent test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_simulated_mode():
    """Test simulated mode as fallback."""
    print("\n🎭 Testing simulated mode fallback...")
    print("-" * 50)
    
    # Temporarily set to simulated mode
    os.environ["APP_MODE"] = "simulated"
    
    from agents.world_builder import WorldBuilder
    
    try:
        agent = WorldBuilder(verbose=True)
        task = "Create a test world setting"
        response = agent.create_world_setting("test", "")
        
        print(f"Simulated response ({len(response)} characters):")
        print("-" * 40)
        print(response[:200] + "..." if len(response) > 200 else response)
        print("-" * 40)
        
        print("✅ Simulated mode works correctly")
        
        # Restore original mode
        os.environ["APP_MODE"] = "real"
        return True
        
    except Exception as e:
        print(f"❌ Simulated mode test failed: {e}")
        os.environ["APP_MODE"] = "real"
        return False


def main():
    """Main test function."""
    print("🧪 DeepSeek API Integration Test")
    print("=" * 60)
    
    # Check if .env file exists
    if not os.path.exists(".env"):
        print("❌ .env file not found")
        print("💡 Please create .env file from .env.example")
        return False
    
    # Read .env file to check if API key is still placeholder
    with open(".env", "r") as f:
        content = f.read()
        if "your_deepseek_api_key_here" in content:
            print("⚠️  Warning: Using placeholder API key in .env file")
            print("💡 Please update .env with your actual DeepSeek API key")
            print("\nWould you like to continue with simulated mode? (Y/N)")
            choice = input().strip().lower()
            if choice != 'y':
                return False
    
    tests = [
        ("Configuration", test_configuration),
        ("API Connection", test_api_connection),
        ("Single Agent", test_single_agent),
        ("Simulated Mode", test_simulated_mode),
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n📋 Running test: {test_name}")
        try:
            success = test_func()
            results.append((test_name, success))
        except Exception as e:
            print(f"❌ Test '{test_name}' crashed: {e}")
            results.append((test_name, False))
    
    # Print summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    all_passed = True
    for test_name, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status}: {test_name}")
        if not success:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print("🎉 All tests passed! DeepSeek integration is working.")
        print("\n💡 Next steps:")
        print("   1. Run the full workflow: python workshop.py generate --genre '赛博朋克 + 修仙'")
        print("   2. Check outputs/ directory for generated content")
        print("   3. Experiment with different genres and themes")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        print("\n💡 Troubleshooting tips:")
        print("   1. Ensure your DeepSeek API key is valid and has credits")
        print("   2. Check your internet connection")
        print("   3. Verify .env file format is correct")
        print("   4. Try setting APP_MODE=simulated in .env for testing")
    
    return all_passed


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
