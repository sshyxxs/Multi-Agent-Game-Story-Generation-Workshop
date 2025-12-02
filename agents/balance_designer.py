"""
Balance Designer agent for game balance, difficulty curves, and numerical tuning.
"""

from .base_agent import BaseAgent


class BalanceDesigner(BaseAgent):
    """Agent specialized in game balance and numerical design."""
    
    def __init__(self, llm_config=None, verbose=True):
        role = "Balance Designer"
        goal = "Ensure game balance, fair difficulty curves, and well-tuned numerical systems that provide engaging and fair gameplay"
        backstory = """You are a meticulous balance designer and systems analyst with extensive 
        experience in game balancing, numerical tuning, and player psychology. You have worked on 
        competitive games, RPGs, strategy games, and more. Your expertise includes creating progression 
        curves, tuning combat systems, balancing resource economies, and designing difficulty systems 
        that are challenging but fair. You understand player skill curves, engagement metrics, and 
        how to create systems that feel rewarding without being frustrating. You're known for your 
        data-driven approach and ability to identify balance issues before they become problems."""
        
        super().__init__(
            role=role,
            goal=goal,
            backstory=backstory,
            llm_config=llm_config,
            verbose=verbose
        )
    
    def analyze_balance(self, gameplay_mechanics: str, level_designs: str) -> str:
        """
        Analyze and provide balance feedback.
        
        Args:
            gameplay_mechanics: Gameplay mechanics document
            level_designs: Level designs document
            
        Returns:
            Balance analysis report
        """
        task = f"Analyze balance for these gameplay mechanics and levels. Mechanics: {gameplay_mechanics[:200]}... Levels: {level_designs[:200]}..."
        return self.execute_task(task)
    
    def design_difficulty_curve(self, story_pacing: str, level_count: int) -> str:
        """
        Design difficulty progression curve.
        
        Args:
            story_pacing: Story pacing information
            level_count: Number of levels
            
        Returns:
            Difficulty curve design
        """
        task = f"Design a difficulty progression curve for {level_count} levels with this story pacing: {story_pacing[:200]}..."
        return self.execute_task(task)
    
    def tune_numerical_systems(self, game_systems: str, target_playtime: str = "20 hours") -> str:
        """
        Tune numerical values for game systems.
        
        Args:
            game_systems: Description of game systems
            target_playtime: Target total playtime
            
        Returns:
            Numerical tuning document
        """
        task = f"Tune numerical values for these game systems targeting {target_playtime} playtime: {game_systems[:200]}..."
        return self.execute_task(task)
