"""
LLM client for making API calls to various providers (DeepSeek, OpenAI, etc.)
"""

import os
import json
from typing import Dict, Any, Optional
import openai
from openai import OpenAI


class LLMClient:
    """Client for making LLM API calls."""
    
    @staticmethod
    def create_client(provider: str = "deepseek", config: Optional[Dict[str, Any]] = None) -> Any:
        """
        Create an LLM client for the specified provider.
        
        Args:
            provider: "deepseek", "openai", or "simulated"
            config: Provider configuration
            
        Returns:
            Client instance or None for simulated mode
        """
        if provider == "simulated":
            return None
        
        if config is None:
            config = {}
        
        api_key = config.get("api_key")
        base_url = config.get("base_url")
        
        if not api_key:
            raise ValueError(f"API key required for {provider}")
        
        if provider == "deepseek":
            # DeepSeek uses OpenAI-compatible API
            client = OpenAI(
                api_key=api_key,
                base_url=base_url or "https://api.deepseek.com"
            )
            return client
        
        elif provider == "openai":
            # OpenAI official API
            client = OpenAI(api_key=api_key)
            return client
        
        else:
            raise ValueError(f"Unsupported provider: {provider}")
    
    @staticmethod
    def generate_response(
        provider: str,
        config: Dict[str, Any],
        prompt: str,
        system_prompt: Optional[str] = None,
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None
    ) -> str:
        """
        Generate a response using the specified LLM provider.
        
        Args:
            provider: LLM provider
            config: Provider configuration
            prompt: User prompt
            system_prompt: System prompt (optional)
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            
        Returns:
            Generated response text
        """
        if provider == "simulated":
            return LLMClient._generate_simulated_response(prompt)
        
        try:
            client = LLMClient.create_client(provider, config)
            
            if client is None:
                return LLMClient._generate_simulated_response(prompt)
            
            # Prepare messages
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            
            # Prepare parameters
            params = {
                "model": config.get("model", "deepseek-chat"),
                "messages": messages,
                "temperature": temperature or config.get("temperature", 0.7),
                "max_tokens": max_tokens or config.get("max_tokens", 2000),
            }
            
            # Make API call
            response = client.chat.completions.create(**params)
            
            # Extract response text
            if response.choices and len(response.choices) > 0:
                return response.choices[0].message.content
            else:
                return "No response generated."
                
        except Exception as e:
            error_msg = f"Error calling {provider} API: {str(e)}"
            print(f"⚠️  {error_msg}")
            print("   Falling back to simulated response.")
            return LLMClient._generate_simulated_response(prompt)
    
    @staticmethod
    def _generate_simulated_response(prompt: str) -> str:
        """Generate a simulated response for testing/demo purposes."""
        # Simple simulated response based on prompt length
        prompt_words = len(prompt.split())
        
        if prompt_words < 10:
            return f"# Simulated Response\n\nBased on your request: '{prompt[:50]}...'\n\nI would generate detailed content about this topic, including key elements, design considerations, and implementation suggestions."
        else:
            return f"""# Detailed Analysis

## Task Overview
Your request: "{prompt[:100]}..."

## Key Considerations
1. **Core Concept**: This involves combining multiple elements in innovative ways
2. **Design Principles**: Balance between creativity and practicality
3. **Implementation Strategy**: Gradual development with iterative refinement

## Recommendations
- Start with a prototype to test core mechanics
- Gather feedback from target audience
- Iterate based on testing results

## Next Steps
1. Define clear success metrics
2. Create detailed specification document
3. Develop implementation timeline

*Note: This is a simulated response. With real API integration, you would get more specific and creative content.*"""
    
    @staticmethod
    def test_connection(provider: str, config: Dict[str, Any]) -> bool:
        """
        Test connection to the LLM provider.
        
        Args:
            provider: LLM provider
            config: Provider configuration
            
        Returns:
            True if connection successful, False otherwise
        """
        if provider == "simulated":
            print("✅ Simulated mode - no connection needed")
            return True
        
        try:
            client = LLMClient.create_client(provider, config)
            
            if client is None:
                return False
            
            # Simple test prompt
            test_prompt = "Hello, please respond with just 'OK' if you can hear me."
            
            response = client.chat.completions.create(
                model=config.get("model", "deepseek-chat"),
                messages=[{"role": "user", "content": test_prompt}],
                max_tokens=10,
                temperature=0.1
            )
            
            if response.choices and len(response.choices) > 0:
                print(f"✅ {provider.upper()} API connection successful")
                print(f"   Model: {config.get('model')}")
                return True
            else:
                print(f"❌ {provider.upper()} API returned empty response")
                return False
                
        except Exception as e:
            print(f"❌ {provider.upper()} API connection failed: {str(e)}")
            return False
