"""
World Builder agent for creating game worlds, settings, and lore.
"""

from .base_agent import BaseAgent


class WorldBuilder(BaseAgent):
    """Agent specialized in world-building and lore creation."""
    
    def __init__(self, llm_config=None, verbose=True):
        role = "World Builder"
        goal = "Create immersive, coherent, and detailed game worlds with rich lore, history, and rules"
        backstory = """You are an experienced world-builder and lore master with decades of experience 
        creating fictional universes for games, novels, and films. You have a deep understanding of 
        world-building principles, cultural anthropology, history, and speculative fiction. You excel 
        at creating coherent ecosystems of technology, magic, politics, and society that feel authentic 
        and engaging. Your worlds are known for their depth, internal consistency, and ability to 
        inspire compelling stories."""
        
        super().__init__(
            role=role,
            goal=goal,
            backstory=backstory,
            llm_config=llm_config,
            verbose=verbose
        )
    
    def create_world_setting(self, genre: str, themes: str = "") -> str:
        """
        Create a complete world setting based on genre and themes.
        
        Args:
            genre: The genre(s) of the world (e.g., "赛博朋克 + 修仙")
            themes: Additional themes or requirements
            
        Returns:
            World setting document
        """
        task = f"Create a detailed world setting for a {genre} game. Themes: {themes}"
        return self.execute_task(task)
    
    def define_world_rules(self, world_description: str) -> str:
        """
        Define the fundamental rules and systems of the world.
        
        Args:
            world_description: Description of the world
            
        Returns:
            World rules document
        """
        task = f"Define the fundamental rules and systems for this world: {world_description}"
        return self.execute_task(task)
    
    def create_races_factions(self, world_context: str) -> str:
        """
        Create races, factions, and cultures for the world.
        
        Args:
            world_context: Context about the world
            
        Returns:
            Races and factions document
        """
        task = f"Create interesting races, factions, and cultures for this world: {world_context}"
        return self.execute_task(task)
