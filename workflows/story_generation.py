"""
Main workflow for story/game generation with multiple agents.
"""

import os
from typing import Dict, List, Optional
from datetime import datetime

from agents.world_builder import WorldBuilder
from agents.story_writer import StoryWriter
from agents.level_designer import LevelDesigner
from agents.art_director import ArtDirector
from agents.balance_designer import BalanceDesigner


class StoryGenerationWorkflow:
    """Orchestrates multiple agents to generate a complete game design."""
    
    def __init__(self, genre: str, themes: str = "", verbose: bool = True):
        """
        Initialize the workflow with a genre and themes.
        
        Args:
            genre: The genre(s) of the game (e.g., "赛博朋克 + 修仙")
            themes: Additional themes or requirements
            verbose: Whether to enable verbose output
        """
        self.genre = genre
        self.themes = themes
        self.verbose = verbose
        
        # Initialize agents
        self.agents = {
            "world_builder": WorldBuilder(verbose=verbose),
            "story_writer": StoryWriter(verbose=verbose),
            "level_designer": LevelDesigner(verbose=verbose),
            "art_director": ArtDirector(verbose=verbose),
            "balance_designer": BalanceDesigner(verbose=verbose),
        }
        
        # Storage for generated content
        self.generated_content = {}
        
        # Conflict tracking
        self.conflicts = []
    
    def run(self) -> Dict[str, str]:
        """
        Run the complete generation workflow.
        
        Returns:
            Dictionary containing all generated content
        """
        if self.verbose:
            print(f"🚀 Starting game generation workflow for: {self.genre}")
            if self.themes:
                print(f"   Themes: {self.themes}")
            print("-" * 50)
        
        # Step 1: World Building
        if self.verbose:
            print("🌍 Step 1: World Building...")
        self.generated_content["world_setting"] = self.agents["world_builder"].create_world_setting(
            self.genre, self.themes
        )
        self.generated_content["world_rules"] = self.agents["world_builder"].define_world_rules(
            self.generated_content["world_setting"]
        )
        self.generated_content["races_factions"] = self.agents["world_builder"].create_races_factions(
            self.generated_content["world_setting"]
        )
        
        # Step 2: Story Writing
        if self.verbose:
            print("📖 Step 2: Story Writing...")
        self.generated_content["main_story"] = self.agents["story_writer"].create_main_story(
            self.generated_content["world_setting"], self.genre
        )
        self.generated_content["side_quests"] = self.agents["story_writer"].create_side_quests(
            self.generated_content["world_setting"], self.generated_content["main_story"]
        )
        
        # Step 3: Level Design
        if self.verbose:
            print("🎮 Step 3: Level Design...")
        self.generated_content["level_designs"] = self.agents["level_designer"].design_levels(
            self.generated_content["main_story"], self.generated_content["world_setting"]
        )
        self.generated_content["gameplay_mechanics"] = self.agents["level_designer"].create_gameplay_mechanics(
            self.genre, self.generated_content["world_rules"]
        )
        
        # Step 4: Art Direction
        if self.verbose:
            print("🎨 Step 4: Art Direction...")
        self.generated_content["visual_style"] = self.agents["art_director"].define_visual_style(
            self.genre, self.themes
        )
        
        # Step 5: Balance Design
        if self.verbose:
            print("⚖️ Step 5: Balance Design...")
        self.generated_content["balance_analysis"] = self.agents["balance_designer"].analyze_balance(
            self.generated_content["gameplay_mechanics"], self.generated_content["level_designs"]
        )
        self.generated_content["difficulty_curve"] = self.agents["balance_designer"].design_difficulty_curve(
            self.generated_content["main_story"], 5  # Assuming 5 levels
        )
        
        # Step 6: Simulate conflicts and resolutions
        if self.verbose:
            print("💥 Step 6: Conflict Simulation...")
        self._simulate_conflicts()
        
        if self.verbose:
            print("✅ Generation complete!")
            print(f"📊 Generated {len(self.generated_content)} content pieces")
            if self.conflicts:
                print(f"⚠️  Simulated {len(self.conflicts)} conflicts")
        
        return self.generated_content
    
    def _simulate_conflicts(self):
        """Simulate conflicts between agents and their resolutions."""
        # Conflict 1: Story Writer vs Balance Designer (pacing)
        conflict1 = {
            "agents": ["Story Writer", "Balance Designer"],
            "issue": "Story pacing vs. gameplay pacing",
            "resolution": "Compromise: Adjust story beats to match difficulty curve peaks"
        }
        self.conflicts.append(conflict1)
        
        # Conflict 2: Art Director vs World Builder (aesthetic consistency)
        conflict2 = {
            "agents": ["Art Director", "World Builder"],
            "issue": "Visual style doesn't match world lore",
            "resolution": "Collaborate on hybrid aesthetic that respects both vision and lore"
        }
        self.conflicts.append(conflict2)
        
        # Conflict 3: Level Designer vs Balance Designer (difficulty)
        conflict3 = {
            "agents": ["Level Designer", "Balance Designer"],
            "issue": "Level 3 is too difficult according to balance analysis",
            "resolution": "Redesign encounter while maintaining narrative significance"
        }
        self.conflicts.append(conflict3)
    
    def save_output(self, output_dir: str = "./outputs"):
        """
        Save generated content to files.
        
        Args:
            output_dir: Directory to save output files
        """
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        base_filename = f"game_design_{self.genre.replace(' ', '_').replace('+', '_')}_{timestamp}"
        
        # Save individual files
        for key, content in self.generated_content.items():
            filename = os.path.join(output_dir, f"{base_filename}_{key}.txt")
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"=== {key.replace('_', ' ').title()} ===\n\n")
                f.write(content)
                f.write("\n\n")
        
        # Save summary file
        summary_file = os.path.join(output_dir, f"{base_filename}_SUMMARY.md")
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write(f"# Game Design: {self.genre}\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            f.write("## Overview\n")
            f.write(f"Genre: {self.genre}\n")
            if self.themes:
                f.write(f"Themes: {self.themes}\n")
            f.write(f"\n## Generated Content ({len(self.generated_content)} pieces)\n")
            
            for key in self.generated_content:
                f.write(f"- {key.replace('_', ' ').title()}\n")
            
            if self.conflicts:
                f.write("\n## Simulated Conflicts & Resolutions\n")
                for i, conflict in enumerate(self.conflicts, 1):
                    f.write(f"\n### Conflict {i}\n")
                    f.write(f"**Agents:** {', '.join(conflict['agents'])}\n")
                    f.write(f"**Issue:** {conflict['issue']}\n")
                    f.write(f"**Resolution:** {conflict['resolution']}\n")
        
        if self.verbose:
            print(f"💾 Output saved to: {output_dir}/")
            print(f"   Summary: {summary_file}")
    
    def get_conflicts(self) -> List[Dict]:
        """Get list of simulated conflicts."""
        return self.conflicts
    
    def print_summary(self):
        """Print a summary of the generation results."""
        print("\n" + "="*60)
        print(f"GAME DESIGN SUMMARY: {self.genre}")
        print("="*60)
        
        print(f"\n📁 Generated Content:")
        for key, content in self.generated_content.items():
            print(f"  • {key.replace('_', ' ').title()}: {len(content)} chars")
        
        if self.conflicts:
            print(f"\n⚠️  Simulated Conflicts:")
            for conflict in self.conflicts:
                print(f"  • {conflict['agents'][0]} vs {conflict['agents'][1]}: {conflict['issue']}")
        
        print("\n" + "="*60)
