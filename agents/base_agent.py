"""
Base agent class for the multi-agent workshop.
Provides common functionality for all specialized agents.
Supports both simulated mode and real API mode (DeepSeek, OpenAI, etc.)
"""

from typing import Optional, Dict, Any
import random
from utils.config import Config


class BaseAgent:
    """Base class for all workshop agents."""
    
    def __init__(
        self,
        role: str,
        goal: str,
        backstory: str,
        llm_config: Optional[Dict[str, Any]] = None,
        verbose: bool = True,
        allow_delegation: bool = False
    ):
        """
        Initialize a base agent.
        
        Args:
            role: The agent's role (e.g., "World Builder", "Story Writer")
            goal: The agent's primary goal
            backstory: Background story explaining the agent's expertise
            llm_config: LLM configuration (defaults based on mode)
            verbose: Whether to enable verbose output
            allow_delegation: Whether the agent can delegate tasks
        """
        self.role = role
        self.goal = goal
        self.backstory = backstory
        self.verbose = verbose
        self.allow_delegation = allow_delegation
        
        # Get configuration based on application mode
        if llm_config is None:
            if Config.is_simulated_mode():
                llm_config = {
                    "model": "simulated-gpt",
                    "temperature": 0.7,
                    "max_tokens": 2000,
                    "provider": "simulated"
                }
            else:
                provider = Config.get_default_provider()
                try:
                    llm_config = Config.get_llm_config(provider)
                    llm_config["provider"] = provider
                except ValueError:
                    # Fallback to simulated mode if API config is invalid
                    llm_config = {
                        "model": "simulated-gpt",
                        "temperature": 0.7,
                        "max_tokens": 2000,
                        "provider": "simulated"
                    }
        
        self.llm_config = llm_config
        self.provider = llm_config.get("provider", "simulated")
        
        if self.verbose:
            mode = "SIMULATED" if self.provider == "simulated" else f"REAL ({self.provider.upper()})"
            print(f"  🤖 {self.role} initialized in {mode} mode")
    
    def execute_task(self, task_description: str) -> str:
        """
        Execute a task with this agent.
        
        Args:
            task_description: Description of the task to perform
            
        Returns:
            The agent's output as a string
        """
        from utils.llm_client import LLMClient
        
        # Create system prompt based on agent role and expertise
        system_prompt = f"""You are {self.role}, an expert in your field.
        
Role: {self.role}
Goal: {self.goal}
Background: {self.backstory}

Please provide a detailed, creative, and professional response that demonstrates your expertise.
Focus on practical implementation while maintaining creativity and innovation."""
        
        # Create user prompt with task description
        user_prompt = f"""Task: {task_description}

Please provide a comprehensive response that includes:
1. Key concepts and principles
2. Practical implementation suggestions
3. Potential challenges and solutions
4. Creative ideas and innovations
5. Next steps or recommendations

Format your response in a clear, organized manner suitable for a game design document."""
        
        # Generate response using LLM client
        response = LLMClient.generate_response(
            provider=self.provider,
            config=self.llm_config,
            prompt=user_prompt,
            system_prompt=system_prompt,
            max_tokens=self.llm_config.get("max_tokens", 2000),
            temperature=self.llm_config.get("temperature", 0.7)
        )
        
        return response
    
    def critique(self, content: str, critique_perspective: str = "general") -> str:
        """
        Provide critique from this agent's perspective.
        
        Args:
            content: The content to critique
            critique_perspective: Specific perspective for critique
            
        Returns:
            Critique feedback
        """
        return f"[{self.role} critique on '{critique_perspective}': {content[:50]}...]"
    
    def __str__(self) -> str:
        """String representation of the agent."""
        return f"{self.role} Agent: {self.goal}"
