# Multi-Agent Game/Story Generation Workshop

A simplified multi-agent collaborative game/story generation workshop that uses multiple AI agents to collaboratively generate complete worldviews, storylines, and gameplay designs.

## Concept

Using multiple agents to collaboratively generate a complete worldview + storyline + gameplay, similar to an "AI writers' room + game design team".

### Agent Roles

1. **World Builder** - Constructs world rules, history, races
2. **Story Writer** - Writes main/side quests
3. **Level Designer** - Designs level pacing and gameplay based on the story
4. **Art Director** - Describes visual style, scenes, and character designs in text
5. **Balance Designer** - Responsible for checking numerical balance and difficulty curves

### Key Features

- **Input**: A general theme (e.g., "Cyberpunk + Xianxia")
- **Output**:
  - World setting documents
  - Character profile cards
  - Multi-chapter main story + multiple side quests
  - Design ideas and gameplay descriptions for each level
- **Conflict Simulation**: Agents can have "conflicts" (e.g., the writer wants artistic direction while the balance designer criticizes pacing issues), negotiating compromise solutions

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd multi-agent
```

2. Create a virtual environment and install dependencies:
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate

pip install -r requirements.txt
```

3. Configure API keys (DeepSeek or OpenAI):
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Edit the `.env` file and enter your DeepSeek API key:
     ```
     DEEPSEEK_API_KEY=your_deepseek_api_key_here
     ```
   - Get DeepSeek API key: Visit [DeepSeek Platform](https://platform.deepseek.com/)
   - Or use OpenAI: Set `OPENAI_API_KEY` and change `APP_MODE=real`

4. Test API connection:
```bash
python test_deepseek.py
```

## Usage

### Basic Generation

```bash
# Generate game design for cyberpunk + xianxia
python workshop.py generate --genre "赛博朋克 + 修仙"

# Generate design with specific themes
python workshop.py generate --genre "Fantasy + Steampunk" --themes "Time Travel, Mechanical Life"

# Quiet mode (reduced output)
python workshop.py generate --genre "Sci-Fi" --quiet

# Specify output directory
python workshop.py generate --genre "Horror" --output ./my_designs
```

### Other Commands

```bash
# View available agents
python workshop.py list

# View version information
python workshop.py version

# View help
python workshop.py --help
python workshop.py generate --help
```

## Project Structure

```
multi-agent/
├── workshop.py              # Main CLI entry point
├── requirements.txt         # Dependencies
├── README.md               # Documentation
├── agents/                 # Agent definitions
│   ├── __init__.py
│   ├── base_agent.py       # Base agent class
│   ├── world_builder.py    # World Builder
│   ├── story_writer.py     # Story Writer
│   ├── level_designer.py   # Level Designer
│   ├── art_director.py     # Art Director
│   └── balance_designer.py # Balance Designer
├── workflows/              # Workflows
│   ├── __init__.py
│   └── story_generation.py # Main generation workflow
├── utils/                  # Utility functions
│   └── __init__.py
└── outputs/                # Generated output directory
    └── README.md
```

## Workflow

1. **World Building** - World Builder creates the foundation world
2. **Story Creation** - Story Writer creates main story based on the world
3. **Level Design** - Level Designer designs game levels based on the story
4. **Art Direction** - Art Director defines visual style
5. **Balance Design** - Balance Designer adjusts difficulty and numerical values
6. **Conflict Resolution** - Simulates conflicts and negotiations between agents

## Technology Stack

- **Python 3.9+** - Main programming language
- **CrewAI** - Multi-agent collaboration framework
- **DeepSeek API** - Primary AI model interface (OpenAI-compatible format)
- **OpenAI API** - Alternative AI model interface
- **argparse** - CLI interface
- **python-dotenv** - Environment variable management

## Operation Modes

### 1. Simulated Mode (Default)
- No API key required
- Uses predefined response templates
- Suitable for quick demos and testing

### 2. Real API Mode
- Requires DeepSeek or OpenAI API key
- Generates real AI content
- More creative and diverse output
- Set `APP_MODE=real` and configure API key

## Current Limitations

1. **Simulated Output**: Current version uses simulated LLM output rather than real API calls
2. **Simplified Conflicts**: Conflict resolution is predefined rather than dynamically generated
3. **Basic Functionality**: Implements core concepts but has limited extensibility

## Future Extensions

1. **Real API Integration**: Connect to real OpenAI/Claude/local models
2. **Dynamic Conflicts**: Implement real negotiation logic between agents
3. **More Agents**: Add player simulation, tester, and other roles
4. **Visual Interface**: Add web or GUI interface
5. **Export Formats**: Support JSON, YAML, game engine format exports

## Example Output

### Chinese Theme Example
Running `python workshop.py generate --genre "赛博朋克 + 修仙"` will generate files with Chinese names:

```
outputs/
├── game_design_赛博朋克_修仙_20251202_212730_world_setting.txt
├── game_design_赛博朋克_修仙_20251202_212730_world_rules.txt
├── game_design_赛博朋克_修仙_20251202_212730_main_story.txt
├── game_design_赛博朋克_修仙_20251202_212730_side_quests.txt
├── game_design_赛博朋克_修仙_20251202_212730_level_designs.txt
├── game_design_赛博朋克_修仙_20251202_212730_visual_style.txt
├── game_design_赛博朋克_修仙_20251202_212730_balance_analysis.txt
└── game_design_赛博朋克_修仙_20251202_212730_SUMMARY.md
```

### English Theme Example
Running `python workshop.py generate --genre "Cyberpunk Fantasy" --themes "AI, Magic, Megacities"` will generate:

```
outputs/
├── game_design_Cyberpunk_Fantasy_20251202_212730_world_setting.txt
├── game_design_Cyberpunk_Fantasy_20251202_212730_world_rules.txt
├── game_design_Cyberpunk_Fantasy_20251202_212730_main_story.txt
├── game_design_Cyberpunk_Fantasy_20251202_212730_side_quests.txt
├── game_design_Cyberpunk_Fantasy_20251202_212730_level_designs.txt
├── game_design_Cyberpunk_Fantasy_20251202_212730_visual_style.txt
├── game_design_Cyberpunk_Fantasy_20251202_212730_balance_analysis.txt
└── game_design_Cyberpunk_Fantasy_20251202_212730_SUMMARY.md
```

Each generated file contains detailed, professionally formatted content suitable for game design documentation.

## License

MIT License
