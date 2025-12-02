"""
Level Designer agent for creating game levels, challenges, and gameplay mechanics.
"""

from .base_agent import BaseAgent


class LevelDesigner(BaseAgent):
    """Agent specialized in level design and gameplay mechanics."""
    
    def __init__(self, llm_config=None, verbose=True):
        role = "Level Designer"
        goal = "Design engaging levels, challenges, and gameplay mechanics that complement the narrative and world"
        backstory = """You are a veteran level designer with experience across multiple game genres 
        and platforms. You have worked on everything from tight platformer levels to expansive open-world 
        environments. Your expertise includes pacing, difficulty curves, player guidance, environmental 
        storytelling, and creating memorable gameplay moments. You understand how to translate narrative 
        beats into gameplay and how to create levels that teach mechanics organically. You're skilled 
        at balancing challenge with accessibility and creating spaces that feel both intentional and 
        explorable."""
        
        super().__init__(
            role=role,
            goal=goal,
            backstory=backstory,
            llm_config=llm_config,
            verbose=verbose
        )
    
    def design_levels(self, story_arc: str, world_setting: str, count: int = 5) -> str:
        """
        Design levels based on story arc and world setting.
        
        Args:
            story_arc: The main story arc
            world_setting: World setting document
            count: Number of levels to design
            
        Returns:
            Level designs document
        """
        task = f"Design {count} levels for this story and world. Story: {story_arc[:200]}... World: {world_setting[:200]}..."
        return self.execute_task(task)
    
    def create_gameplay_mechanics(self, genre: str, world_rules: str) -> str:
        """
        Create gameplay mechanics suited to the genre and world.
        
        Args:
            genre: Game genre
            world_rules: World rules document
            
        Returns:
            Gameplay mechanics document
        """
        task = f"Create engaging gameplay mechanics for a {genre} game with these world rules: {world_rules[:200]}..."
        return self.execute_task(task)
    
    def design_challenges(self, level_context: str, difficulty: str = "medium") -> str:
        """
        Design challenges and encounters for levels.
        
        Args:
            level_context: Level description
            difficulty: Difficulty level (easy, medium, hard)
            
        Returns:
            Challenges document
        """
        task = f"Design {difficulty} difficulty challenges for this level: {level_context[:200]}..."
        return self.execute_task(task)
