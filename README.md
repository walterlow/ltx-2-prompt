# LTX-2 Prompting

Expert video prompt engineering for the LTX-2 AI video generation model. Includes a skill for agentic coding assistants and SDK integrations for Python and TypeScript.

## What's Inside

```
ltx-2-prompt/
├── skill/                    # Agentic skill definition
│   ├── SKILL.md              # Main skill file (for Claude, Cursor, etc.)
│   ├── references/           # Prompt engineering knowledge base
│   └── workflows/            # Step-by-step prompt creation guides
└── agent-sdk/                # Claude Agent SDK integrations
    ├── python/               # Python implementation
    ├── typescript/           # TypeScript implementation
    └── examples/             # Usage examples
```

## The Skill

The skill transforms any idea into a production-ready LTX-2 video prompt. It encapsulates:

- **The 6 Essential Elements**: Shot establishment, scene setting, action flow, character definition, camera movement, audio description
- **Cinematography vocabulary**: Shot types, camera movements, film terminology
- **Visual style guides**: Lighting, atmosphere, color palettes, textures
- **Audio/dialogue formatting**: Ambient sounds, music cues, dialogue with delivery style
- **LTX-2 limitations**: What to avoid (text, complex physics, overcrowding)

### Trigger Phrases

The skill activates on: `"LTX"`, `"video prompt"`, `"generate video"`, `"AI video"`, `"craft a prompt"`, `"video generation"`, or any text-to-video request.

### Example

**Input:** "a samurai in cherry blossom rain"

**Output:**
```
A cinematic wide shot of a lone samurai standing motionless in a traditional Japanese garden. Cherry blossom petals fall like pink snow around him, drifting slowly through warm afternoon light. He wears weathered armor, hand resting on his katana's hilt, eyes closed in meditation. The camera slowly pushes in as a gentle breeze stirs his robes and scatters more petals. He opens his eyes, draws his blade in one fluid motion, the steel catching sunlight. The camera tracks the arc of the blade as petals split in its path. Soft ambient wind and the whisper of falling blossoms fill the air. Painterly aesthetic with soft focus background and golden hour lighting.
```

## Agent SDK

Programmatic access to the prompting engine via Claude Agent SDK.

### Python

```bash
pip install claude-agent-sdk
```

```python
from claude_agent_sdk import query, ClaudeAgentOptions
from agent_sdk.python.ltx2_prompting import create_ltx2_mcp_server

ltx2 = create_ltx2_mcp_server()

async for msg in query(
    prompt="Create a horror video prompt about a haunted lighthouse",
    options=ClaudeAgentOptions(
        mcp_servers={"ltx2": ltx2},
        allowed_tools=["mcp__ltx2__craft_ltx2_prompt"]
    )
):
    print(msg)
```

### TypeScript

```bash
npm install @anthropic-ai/claude-agent-sdk zod
```

```typescript
import { query } from '@anthropic-ai/claude-agent-sdk';
import { createLtx2McpServer } from './agent-sdk/typescript/ltx2-prompting';

const ltx2 = await createLtx2McpServer();

for await (const msg of query({
  prompt: "Create a sci-fi video prompt about first contact",
  options: {
    mcpServers: { ltx2 },
    allowedTools: ["mcp__ltx2__craft_ltx2_prompt"]
  }
})) {
  console.log(msg);
}
```

### Standalone CLI

```bash
# Craft a prompt
python agent-sdk/python/ltx2_prompting.py "a robot in the rain"

# Get examples by category
python agent-sdk/python/ltx2_prompting.py --examples horror

# Refine an existing prompt
python agent-sdk/python/ltx2_prompting.py --refine "A man walked sadly"

# Access knowledge base
python agent-sdk/python/ltx2_prompting.py --knowledge camera
```

## Available Tools

| Tool | Description |
|------|-------------|
| `craft_ltx2_prompt` | Create expert prompts from ideas |
| `refine_ltx2_prompt` | Analyze and improve existing prompts |
| `get_ltx2_examples` | Curated examples by category (horror, action, comedy, romantic, scifi) |
| `get_ltx2_knowledge` | Query the knowledge base (camera, lighting, styles, emotions) |

## Knowledge Base Topics

- **anatomy** - The 6 essential prompt elements
- **strengths** - What LTX-2 excels at
- **limitations** - What to avoid
- **camera** - Camera movement vocabulary
- **lighting** - Lighting options and moods
- **styles** - Style markers and aesthetics
- **emotions** - Emotion-to-visual cue mappings

## License

MIT
