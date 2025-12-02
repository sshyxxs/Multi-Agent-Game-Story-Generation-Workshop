"""
Configuration management for the multi-agent workshop.
Supports both simulated mode and real API mode (DeepSeek, OpenAI, etc.)
"""

import os
from typing import Optional, Dict, Any
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Configuration manager for the application."""
    
    # Application modes
    MODE_SIMULATED = "simulated"
    MODE_REAL = "real"
    
    @staticmethod
    def get_mode() -> str:
        """Get the application mode."""
        return os.getenv("APP_MODE", Config.MODE_SIMULATED).lower()
    
    @staticmethod
    def is_simulated_mode() -> bool:
        """Check if running in simulated mode."""
        return Config.get_mode() == Config.MODE_SIMULATED
    
    @staticmethod
    def is_real_mode() -> bool:
        """Check if running in real API mode."""
        return Config.get_mode() == Config.MODE_REAL
    
    @staticmethod
    def get_deepseek_config() -> Dict[str, Any]:
        """Get DeepSeek API configuration."""
        api_key = os.getenv("DEEPSEEK_API_KEY")
        base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
        
        if not api_key:
            raise ValueError(
                "DEEPSEEK_API_KEY not found in environment variables. "
                "Please set it in .env file or environment variables."
            )
        
        return {
            "api_key": api_key,
            "base_url": base_url,
            "model": os.getenv("MODEL_NAME", "deepseek-chat"),
            "temperature": float(os.getenv("MODEL_TEMPERATURE", "0.7")),
            "max_tokens": int(os.getenv("MODEL_MAX_TOKENS", "2000")),
        }
    
    @staticmethod
    def get_openai_config() -> Dict[str, Any]:
        """Get OpenAI API configuration."""
        api_key = os.getenv("OPENAI_API_KEY")
        
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY not found in environment variables. "
                "Please set it in .env file or environment variables."
            )
        
        return {
            "api_key": api_key,
            "model": os.getenv("MODEL_NAME", "gpt-3.5-turbo"),
            "temperature": float(os.getenv("MODEL_TEMPERATURE", "0.7")),
            "max_tokens": int(os.getenv("MODEL_MAX_TOKENS", "2000")),
        }
    
    @staticmethod
    def get_llm_config(provider: str = "deepseek") -> Dict[str, Any]:
        """
        Get LLM configuration for the specified provider.
        
        Args:
            provider: "deepseek", "openai", or "simulated"
            
        Returns:
            Configuration dictionary
        """
        if provider.lower() == "deepseek":
            return Config.get_deepseek_config()
        elif provider.lower() == "openai":
            return Config.get_openai_config()
        elif provider.lower() == "simulated":
            return {
                "model": "simulated-gpt",
                "temperature": 0.7,
                "max_tokens": 2000,
            }
        else:
            raise ValueError(f"Unsupported provider: {provider}")
    
    @staticmethod
    def get_default_provider() -> str:
        """Get the default LLM provider based on available API keys."""
        if os.getenv("DEEPSEEK_API_KEY"):
            return "deepseek"
        elif os.getenv("OPENAI_API_KEY"):
            return "openai"
        else:
            return "simulated"
    
    @staticmethod
    def validate_config() -> bool:
        """Validate the configuration and return True if valid."""
        mode = Config.get_mode()
        
        if mode == Config.MODE_SIMULATED:
            print("✅ Running in SIMULATED mode (no API keys needed)")
            return True
        
        elif mode == Config.MODE_REAL:
            provider = Config.get_default_provider()
            
            if provider == "simulated":
                print("⚠️  Running in REAL mode but no API keys found.")
                print("   Falling back to SIMULATED mode.")
                return True
            
            try:
                config = Config.get_llm_config(provider)
                print(f"✅ Running in REAL mode with {provider.upper()} API")
                print(f"   Model: {config.get('model')}")
                return True
            except ValueError as e:
                print(f"❌ Configuration error: {e}")
                print("   Please check your .env file or environment variables.")
                return False
        
        else:
            print(f"❌ Invalid APP_MODE: {mode}")
            print(f"   Valid modes: {Config.MODE_SIMULATED}, {Config.MODE_REAL}")
            return False
