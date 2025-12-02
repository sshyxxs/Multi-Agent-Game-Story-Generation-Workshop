"""
Story Writer agent for creating narratives, quests, and character arcs.
"""

from .base_agent import BaseAgent


class StoryWriter(BaseAgent):
    """Agent specialized in narrative design and storytelling."""
    
    def __init__(self, llm_config=None, verbose=True):
        role = "Story Writer"
        goal = "Create compelling narratives, character arcs, and engaging quests that bring game worlds to life"
        backstory = """You are an award-winning narrative designer and writer with extensive experience 
        in game development, screenwriting, and interactive storytelling. You have worked on critically 
        acclaimed RPGs, adventure games, and interactive narratives. Your strengths include creating 
        emotionally resonant character arcs, designing branching narratives with meaningful choices, 
        and writing dialogue that feels authentic to each character. You understand how to balance 
        player agency with narrative coherence and know how to create stories that work within 
        game mechanics."""
        
        super().__init__(
            role=role,
            goal=goal,
            backstory=backstory,
            llm_config=llm_config,
            verbose=verbose
        )
    
    def create_main_story(self, world_setting: str, genre: str) -> str:
        """
        Create a main story arc based on world setting.
        
        Args:
            world_setting: The world setting document
            genre: The genre of the story
            
        Returns:
            Main story document
        """
        task = f"Create a compelling main story arc for a {genre} game in this world: {world_setting[:200]}..."
        return self.execute_task(task)
    
    def create_side_quests(self, world_context: str, main_story: str, count: int = 3) -> str:
        """
        Create side quests that complement the main story.
        
        Args:
            world_context: World context
            main_story: Main story document
            count: Number of side quests to create
            
        Returns:
            Side quests document
        """
        task = f"Create {count} interesting side quests for this world and main story. World: {world_context[:150]}... Main story: {main_story[:150]}..."
        return self.execute_task(task)
    
    def create_character_arcs(self, characters: str, story_context: str) -> str:
        """
        Create character development arcs.
        
        Args:
            characters: Character descriptions
            story_context: Story context
            
        Returns:
            Character arcs document
        """
        task = f"Create character development arcs for these characters within this story: Characters: {characters[:200]}... Story: {story_context[:200]}..."
        return self.execute_task(task)
