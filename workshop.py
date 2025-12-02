#!/usr/bin/env python3
"""
Multi-Agent Game/Story Generation Workshop
CLI interface for the multi-agent collaboration system.
"""

import argparse
import sys
import os
from typing import Optional

from workflows.story_generation import StoryGenerationWorkflow


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Multi-Agent Game/Story Generation Workshop",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s generate --genre "赛博朋克 + 修仙"
  %(prog)s generate --genre "奇幻 + 蒸汽朋克" --themes "时间旅行, 机械生命"
  %(prog)s generate --genre "科幻" --output ./my_designs --quiet
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")
    
    # Generate command
    generate_parser = subparsers.add_parser("generate", help="Generate a new game design")
    generate_parser.add_argument(
        "--genre", "-g",
        required=True,
        help="Genre(s) of the game (e.g., '赛博朋克 + 修仙', '奇幻 + 蒸汽朋克')"
    )
    generate_parser.add_argument(
        "--themes", "-t",
        default="",
        help="Additional themes or requirements (comma-separated)"
    )
    generate_parser.add_argument(
        "--output", "-o",
        default="./outputs",
        help="Output directory (default: ./outputs)"
    )
    generate_parser.add_argument(
        "--quiet", "-q",
        action="store_true",
        help="Reduce verbose output"
    )
    generate_parser.add_argument(
        "--agents",
        default="all",
        help="Comma-separated list of agents to use (default: all)"
    )
    
    # List command
    list_parser = subparsers.add_parser("list", help="List available agents and capabilities")
    
    # Version command
    version_parser = subparsers.add_parser("version", help="Show version information")
    
    args = parser.parse_args()
    
    if args.command == "generate":
        run_generate(args)
    elif args.command == "list":
        run_list()
    elif args.command == "version":
        run_version()
    else:
        parser.print_help()
        sys.exit(1)


def run_generate(args):
    """Execute the generate command."""
    print("🎮 Multi-Agent Game Generation Workshop")
    print("=" * 50)
    
    # Create workflow
    workflow = StoryGenerationWorkflow(
        genre=args.genre,
        themes=args.themes,
        verbose=not args.quiet
    )
    
    # Run generation
    try:
        results = workflow.run()
        
        # Save output
        workflow.save_output(args.output)
        
        # Print summary
        if not args.quiet:
            workflow.print_summary()
        
        print(f"\n✅ Successfully generated game design for: {args.genre}")
        if args.themes:
            print(f"   Themes: {args.themes}")
        print(f"   Output saved to: {os.path.abspath(args.output)}")
        
    except Exception as e:
        print(f"❌ Error during generation: {e}")
        sys.exit(1)


def run_list():
    """List available agents and capabilities."""
    print("🤖 Available Agents:")
    print("=" * 50)
    
    agents_info = [
        ("World Builder", "Creates game worlds, settings, lore, and rules"),
        ("Story Writer", "Designs narratives, quests, and character arcs"),
        ("Level Designer", "Creates levels, challenges, and gameplay mechanics"),
        ("Art Director", "Defines visual style, aesthetics, and artistic direction"),
        ("Balance Designer", "Ensures game balance and fair difficulty curves"),
    ]
    
    for role, description in agents_info:
        print(f"• {role}:")
        print(f"  {description}")
        print()
    
    print("🔄 Workflow Process:")
    print("1. World Building → 2. Story Writing → 3. Level Design")
    print("4. Art Direction → 5. Balance Design → 6. Conflict Resolution")


def run_version():
    """Show version information."""
    print("Multi-Agent Game/Story Generation Workshop v1.0.0")
    print("A simplified multi-agent collaboration system for game design")
    print("Built with CrewAI and Python")


if __name__ == "__main__":
    main()
