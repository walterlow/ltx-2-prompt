"""
LTX-2 Prompting - Basic Usage Examples

Run with: python basic_usage.py

Requires:
    pip install claude-agent-sdk
    export ANTHROPIC_API_KEY=sk-ant-...
"""

import asyncio
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from python.ltx2_prompting import (
    craft_ltx2_prompt,
    refine_prompt,
    get_examples,
    get_system_prompt,
    create_ltx2_mcp_server,
    CAMERA_VOCABULARY,
    LIGHTING_OPTIONS,
    STYLE_MARKERS,
)


def example_1_direct_functions():
    """Use the functions directly without the Agent SDK"""
    print("\n" + "=" * 60)
    print("EXAMPLE 1: Direct Function Calls")
    print("=" * 60)

    # Craft a basic prompt
    result = craft_ltx2_prompt(
        idea="a lone astronaut floating in a derelict space station",
        style="cinematic",
        lighting="harsh fluorescent with red emergency lights",
        camera_movement="slowly pushes through the corridor",
    )

    print("\nCrafted Prompt:")
    print("-" * 40)
    print(result["prompt"])
    print("\nTips:", result["tips"])


def example_2_refine_prompt():
    """Analyze and improve an existing prompt"""
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Refine Existing Prompt")
    print("=" * 60)

    # A problematic prompt with common issues
    bad_prompt = """
    A man was walking down the street. He felt very sad about 
    something. There was a sign that said "CAFE" behind him. 
    The camera just kind of follows him.
    """

    result = refine_prompt(bad_prompt)

    print("\nOriginal Prompt:")
    print("-" * 40)
    print(bad_prompt.strip())

    print(f"\nIssues Found: {result['issues_found']}")
    for i, issue in enumerate(result["issues"], 1):
        print(f"  {i}. {issue}")

    print("\nSuggestions:")
    for i, suggestion in enumerate(result["suggestions"], 1):
        print(f"  {i}. {suggestion}")


def example_3_get_examples():
    """Get curated example prompts"""
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Get Examples by Category")
    print("=" * 60)

    categories = ["horror", "comedy", "romantic"]

    for category in categories:
        examples = get_examples(category)
        if examples:
            ex = examples[0]
            print(f"\n[{category.upper()}] {ex['title']}")
            print("-" * 40)
            print(ex["prompt"][:200] + "...")


def example_4_knowledge_base():
    """Access the LTX-2 knowledge base"""
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Knowledge Base")
    print("=" * 60)

    print("\nCamera Vocabulary:")
    print("-" * 40)
    for term, desc in list(CAMERA_VOCABULARY.items())[:5]:
        print(f"  {term}: {desc}")

    print("\nLighting Options:")
    print("-" * 40)
    for light, mood in list(LIGHTING_OPTIONS.items())[:5]:
        print(f"  {light}: {mood}")

    print("\nStyle Markers:")
    print("-" * 40)
    for style, desc in list(STYLE_MARKERS.items())[:5]:
        print(f"  {style}: {desc}")


async def example_5_with_agent_sdk():
    """Use with the Claude Agent SDK (requires SDK installed)"""
    print("\n" + "=" * 60)
    print("EXAMPLE 5: With Claude Agent SDK")
    print("=" * 60)

    try:
        from claude_agent_sdk import query, ClaudeAgentOptions

        # Create the MCP server
        ltx2_server = create_ltx2_mcp_server()

        print("\nQuerying Claude with LTX-2 tools...")
        print("-" * 40)

        async for msg in query(
            prompt="Create a cinematic horror video prompt about a haunted Victorian mansion at night",
            options=ClaudeAgentOptions(
                mcp_servers={"ltx2": ltx2_server},
                allowed_tools=[
                    "mcp__ltx2__craft_ltx2_prompt",
                    "mcp__ltx2__get_ltx2_knowledge",
                ],
            ),
        ):
            if hasattr(msg, "result"):
                print(msg.result)
            elif hasattr(msg, "content"):
                print(msg.content)

    except ImportError:
        print("\nNote: Claude Agent SDK not installed.")
        print("Install with: pip install claude-agent-sdk")
        print("\nShowing system prompt instead:")
        print("-" * 40)
        print(get_system_prompt()[:500] + "...")


async def example_6_system_prompt_approach():
    """Use system prompt for full knowledge injection"""
    print("\n" + "=" * 60)
    print("EXAMPLE 6: System Prompt Approach")
    print("=" * 60)

    try:
        from claude_agent_sdk import query, ClaudeAgentOptions

        print("\nQuerying Claude with LTX-2 expertise via system prompt...")
        print("-" * 40)

        async for msg in query(
            prompt="Create a video prompt for: a samurai meditating under cherry blossoms as petals fall around him",
            options=ClaudeAgentOptions(system_prompt=get_system_prompt()),
        ):
            if hasattr(msg, "result"):
                print(msg.result)
            elif hasattr(msg, "content"):
                print(msg.content)

    except ImportError:
        print("\nNote: Claude Agent SDK not installed.")
        print("Install with: pip install claude-agent-sdk")
        print("\nThe system prompt approach injects full LTX-2 expertise")
        print("into Claude's context, allowing it to craft prompts without")
        print("needing to call tools.")


def main():
    """Run all examples"""
    print("\n" + "#" * 60)
    print("# LTX-2 PROMPTING - USAGE EXAMPLES")
    print("#" * 60)

    # Direct function examples (no SDK needed)
    example_1_direct_functions()
    example_2_refine_prompt()
    example_3_get_examples()
    example_4_knowledge_base()

    # SDK examples (requires claude-agent-sdk)
    asyncio.run(example_5_with_agent_sdk())
    asyncio.run(example_6_system_prompt_approach())

    print("\n" + "=" * 60)
    print("Examples complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
