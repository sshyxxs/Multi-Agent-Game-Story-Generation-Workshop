"""
Art Director agent for visual style, aesthetics, and artistic direction.
"""

from .base_agent import BaseAgent


class ArtDirector(BaseAgent):
    """Agent specialized in visual design and artistic direction."""
    
    def __init__(self, llm_config=None, verbose=True):
        role = "Art Director"
        goal = "Define compelling visual styles, aesthetics, and artistic direction that bring the game world to life visually"
        backstory = """You are a visionary art director with decades of experience in game development, 
        animation, and visual storytelling. You have worked on projects ranging from stylized indie games 
        to AAA photorealistic titles. Your expertise includes color theory, composition, visual pacing, 
        environmental design, character design, and creating cohesive visual identities. You understand 
        how visual style supports narrative and gameplay, and you're skilled at creating art direction 
        that is both distinctive and practical to implement. You have a keen eye for what makes visuals 
        memorable and emotionally resonant."""
        
        super().__init__(
            role=role,
            goal=goal,
            backstory=backstory,
            llm_config=llm_config,
            verbose=verbose
        )
    
    def define_visual_style(self, genre: str, themes: str, mood: str = "") -> str:
        """
        Define the visual style and aesthetics.
        
        Args:
            genre: Game genre
            themes: Key themes
            mood: Desired mood/atmosphere
            
        Returns:
            Visual style document
        """
        task = f"Define a compelling visual style for a {genre} game with themes: {themes}. Mood: {mood}"
        return self.execute_task(task)
    
    def design_characters_visual(self, character_descriptions: str, visual_style: str) -> str:
        """
        Design visual appearance of characters.
        
        Args:
            character_descriptions: Character descriptions
            visual_style: Visual style document
            
        Returns:
            Character visual designs
        """
        task = f"Design visual appearances for characters matching this visual style. Characters: {character_descriptions[:200]}... Style: {visual_style[:200]}..."
        return self.execute_task(task)
    
    def design_environments(self, world_setting: str, visual_style: str) -> str:
        """
        Design visual environments and locations.
        
        Args:
            world_setting: World setting document
            visual_style: Visual style document
            
        Returns:
            Environment designs
        """
        task = f"Design visual environments for this world matching the visual style. World: {world_setting[:200]}... Style: {visual_style[:200]}..."
        return self.execute_task(task)
