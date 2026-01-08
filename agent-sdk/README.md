# LTX-2 Prompting - Claude Agent SDK Integration

This directory contains Claude Agent SDK tools for crafting expert LTX-2 video generation prompts.

## Overview

The LTX-2 Prompting tools allow you to:
- **Craft prompts** - Transform ideas into expert LTX-2 prompts
- **Refine prompts** - Analyze and improve existing prompts
- **Get examples** - Access curated example prompts by category
- **Access knowledge** - Query the LTX-2 prompting knowledge base

## Quick Start

### Python

```bash
# Install the Claude Agent SDK
pip install claude-agent-sdk

# Set your API key
export ANTHROPIC_API_KEY=sk-ant-...
```

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions
from python.ltx2_prompting import create_ltx2_mcp_server, get_system_prompt

async def main():
    # Option 1: Use as MCP tools
    ltx2_server = create_ltx2_mcp_server()
    
    async for msg in query(
        prompt="Create a cinematic horror video prompt about a haunted lighthouse",
        options=ClaudeAgentOptions(
            mcp_servers={"ltx2": ltx2_server},
            allowed_tools=[
                "mcp__ltx2__craft_ltx2_prompt",
                "mcp__ltx2__get_ltx2_examples"
            ]
        )
    ):
        if hasattr(msg, 'result'):
            print(msg.result)

    # Option 2: Use system prompt for full knowledge
    async for msg in query(
        prompt="Create a noir detective video prompt",
        options=ClaudeAgentOptions(
            system_prompt=get_system_prompt()
        )
    ):
        print(msg)

asyncio.run(main())
```

### TypeScript

```bash
# Install dependencies
npm install @anthropic-ai/claude-agent-sdk zod

# Set your API key
export ANTHROPIC_API_KEY=sk-ant-...
```

```typescript
import { query } from '@anthropic-ai/claude-agent-sdk';
import { createLtx2McpServer, getSystemPrompt } from './typescript/ltx2-prompting';

async function main() {
  // Option 1: Use as MCP tools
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

  // Option 2: Use system prompt
  for await (const msg of query({
    prompt: "Create a romantic cafe scene prompt",
    options: {
      systemPrompt: getSystemPrompt()
    }
  })) {
    console.log(msg);
  }
}

main();
```

## Available Tools

### `craft_ltx2_prompt`

Create an expert LTX-2 video prompt from an idea.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| `idea` | string | Yes | The core scene idea |
| `style` | enum | No | Visual style: cinematic, noir, documentary, painterly, cyberpunk, anime, pixar |
| `mood` | string | No | Emotional tone |
| `shotType` | string | No | Camera framing |
| `cameraMovement` | string | No | How camera moves |
| `lighting` | string | No | Lighting style |
| `includeAudio` | boolean | No | Include audio suggestions (default: true) |

**Example:**
```python
result = await craft_ltx2_prompt({
    "idea": "a robot discovering emotions in a rainy alley",
    "style": "cyberpunk",
    "mood": "melancholic",
    "lighting": "neon"
})
```

### `refine_ltx2_prompt`

Analyze an existing prompt and get improvement suggestions.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| `prompt` | string | Yes | The prompt to analyze |

**Returns:** Issues found and specific suggestions for fixes.

### `get_ltx2_examples`

Get curated example prompts.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| `category` | enum | No | Filter: horror, action, comedy, romantic, scifi |

### `get_ltx2_knowledge`

Query the LTX-2 prompting knowledge base.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| `topic` | enum | No | anatomy, strengths, limitations, camera, lighting, styles, emotions, all |

## Integration Patterns

### Pattern 1: Full Agent with Tools

Best when you want Claude to use the tools dynamically:

```python
async for msg in query(
    prompt="Help me create a video prompt for a space battle scene",
    options=ClaudeAgentOptions(
        mcp_servers={"ltx2": create_ltx2_mcp_server()},
        allowed_tools=[
            "mcp__ltx2__craft_ltx2_prompt",
            "mcp__ltx2__refine_ltx2_prompt",
            "mcp__ltx2__get_ltx2_examples",
            "mcp__ltx2__get_ltx2_knowledge"
        ]
    )
):
    print(msg)
```

### Pattern 2: Knowledge Injection via System Prompt

Best when you want Claude to have full expertise without tool calls:

```python
async for msg in query(
    prompt="Create a prompt for: detective in rainy city",
    options=ClaudeAgentOptions(
        system_prompt=get_system_prompt()
    )
):
    print(msg)
```

### Pattern 3: Direct Function Calls (No SDK)

Use the functions directly without the Agent SDK:

```python
from python.ltx2_prompting import craft_ltx2_prompt, refine_prompt, get_examples

# Craft a prompt
result = craft_ltx2_prompt(
    idea="a samurai in cherry blossom rain",
    style="painterly",
    lighting="golden_hour"
)
print(result["prompt"])

# Refine an existing prompt
issues = refine_prompt("A man walking sadly in the rain")
print(issues["suggestions"])

# Get examples
examples = get_examples("horror")
for ex in examples:
    print(f"{ex['title']}: {ex['prompt'][:100]}...")
```

### Pattern 4: Combine with Other Tools

Use LTX-2 prompting alongside other agent capabilities:

```python
from claude_agent_sdk import query, ClaudeAgentOptions

async for msg in query(
    prompt="""
    1. Search for trending video styles in 2024
    2. Create an LTX-2 prompt based on the top trend
    3. Save the prompt to a file
    """,
    options=ClaudeAgentOptions(
        mcp_servers={"ltx2": create_ltx2_mcp_server()},
        allowed_tools=[
            "WebSearch",
            "mcp__ltx2__craft_ltx2_prompt",
            "Write"
        ]
    )
):
    print(msg)
```

## Standalone CLI Usage

### Python

```bash
# Craft a prompt
python python/ltx2_prompting.py "a robot in the rain"

# Get examples
python python/ltx2_prompting.py --examples horror

# Refine a prompt
python python/ltx2_prompting.py --refine "A man was walking sadly"

# Get knowledge
python python/ltx2_prompting.py --knowledge camera
```

## Project Structure

```
agent-sdk/
├── README.md                    # This file
├── python/
│   └── ltx2_prompting.py       # Python SDK implementation
├── typescript/
│   └── ltx2-prompting.ts       # TypeScript SDK implementation
└── examples/
    ├── basic_usage.py          # Python examples
    └── basic_usage.ts          # TypeScript examples
```

## Knowledge Base Topics

The tools include comprehensive LTX-2 prompting knowledge:

- **anatomy** - The 6 essential prompt elements
- **strengths** - What LTX-2 does well
- **limitations** - What to avoid
- **camera** - Camera movement vocabulary
- **lighting** - Lighting options and effects
- **styles** - Style markers and aesthetics
- **emotions** - Emotion-to-visual cue mappings

## Best Practices

1. **Use system prompt for simple requests** - Less overhead, faster response
2. **Use tools for complex workflows** - When you need structured outputs or analysis
3. **Combine with other tools** - LTX-2 prompting works great with web search, file operations
4. **Iterate prompts** - Use `refine_ltx2_prompt` to improve results

## Environment Variables

| Variable | Description |
|----------|-------------|
| `ANTHROPIC_API_KEY` | Your Anthropic API key |
| `CLAUDE_CODE_USE_BEDROCK` | Set to "1" to use AWS Bedrock |
| `CLAUDE_CODE_USE_VERTEX` | Set to "1" to use Google Vertex AI |

## License

MIT License - See parent project for details.
