"""
LTX-2 Prompting Agent SDK Tool

A Claude Agent SDK tool for crafting expert LTX-2 video generation prompts.
Can be used standalone or integrated into larger agent applications.

Usage:
    # Standalone
    python ltx2_prompting.py "a robot discovering emotions"

    # As SDK tool in your agent
    from ltx2_prompting import ltx2_tools, ltx2_mcp_server
"""

import asyncio
import json
from typing import Optional
from dataclasses import dataclass

# ============================================================================
# KNOWLEDGE BASE - Core prompting expertise embedded in the tool
# ============================================================================

PROMPT_ANATOMY = """
The 6 Essential Elements of LTX-2 Prompts:

1. SHOT ESTABLISHMENT - Cinematography terms (wide shot, close-up, tracking shot)
2. SCENE SETTING - Lighting, atmosphere, color palette, textures  
3. ACTION FLOW - Present tense, natural sequence from beginning to end
4. CHARACTER DEFINITION - Age, clothing, physical details, emotions via visual cues
5. CAMERA MOVEMENT - When/how the view shifts, relationship to subject
6. AUDIO DESCRIPTION - Ambient sounds, music, dialogue in "quotation marks"

Format Rules:
- Single flowing paragraph (cohesive scene)
- Present tense verbs for all action
- 4-8 descriptive sentences
- Match detail level to shot scale
- End with style/aesthetic marker
"""

STRENGTHS = """
LTX-2 Excels At:
- Cinematic compositions (wide, medium, close-up shots)
- Emotive human moments (single-subject emotions, gestures)
- Atmosphere & setting (fog, mist, golden hour, rain)
- Clean camera language ("slow dolly in", "handheld tracking")
- Stylized aesthetics (painterly, noir, pixelated)
- Lighting and mood control
- Voice/dialogue in various languages
"""

LIMITATIONS = """
LTX-2 Limitations - AVOID:
- Text and logos (cannot render readable text)
- Complex physics (jumping, juggling, rapid chaotic motion)
- More than 2-3 characters in active focus
- Conflicting/unmotivated light sources
- Internal emotional states without visual cues ("she felt sad")
- Over-complicated prompts (keep to 4-8 sentences)
"""

CAMERA_VOCABULARY = {
    "push_in": "Camera moves toward subject - builds tension/intimacy",
    "pull_back": "Camera moves away - reveals context, creates distance",
    "track": "Camera moves alongside subject - journey, movement",
    "pan": "Camera rotates horizontally - surveys space, reveals",
    "tilt": "Camera rotates vertically - shows height, scale",
    "crane": "Camera rises or descends - perspective shift, epic scope",
    "static": "Camera doesn't move - contemplation, stability",
    "handheld": "Slight natural movement - urgency, documentary feel",
    "orbit": "Camera circles subject - emphasis, examination",
}

LIGHTING_OPTIONS = {
    "golden_hour": "Warm, soft, romantic, nostalgic",
    "blue_hour": "Cool, melancholic, transitional",
    "harsh_midday": "Stark, exposed, unflattering",
    "neon": "Urban, cyberpunk, artificial",
    "candlelight": "Intimate, flickering, warm",
    "backlit": "Silhouette, dramatic, mysterious",
    "overcast": "Soft, diffused, somber",
}

STYLE_MARKERS = {
    "cinematic": "Film-quality, professional framing",
    "noir": "High contrast, shadows, moody",
    "documentary": "Handheld, natural, observational",
    "painterly": "Soft edges, artistic, brush-stroke feel",
    "cyberpunk": "Neon, rain, dystopian tech",
    "anime": "Japanese animation style",
    "pixar": "3D animated, expressive, polished",
}

EMOTION_TO_VISUAL = {
    "sad": "tears streaming down cheeks, shoulders slumped, downcast eyes",
    "happy": "wide smile spreading across face, eyes crinkling with joy",
    "angry": "jaw clenching, fists tightening, nostrils flaring",
    "scared": "wide eyes, backing away slowly, trembling hands",
    "nervous": "darting eyes, wringing hands, shifting weight",
    "tired": "heavy eyelids, slow movements, dark circles under eyes",
    "confused": "furrowed brow, tilted head, uncertain stance",
    "determined": "set jaw, focused gaze, forward lean",
}


# ============================================================================
# CORE PROMPT GENERATION LOGIC
# ============================================================================


@dataclass
class PromptRequest:
    """Request structure for prompt generation"""

    idea: str
    style: Optional[str] = None
    mood: Optional[str] = None
    shot_type: Optional[str] = None
    include_dialogue: bool = False


def craft_ltx2_prompt(
    idea: str,
    style: Optional[str] = None,
    mood: Optional[str] = None,
    shot_type: Optional[str] = None,
    camera_movement: Optional[str] = None,
    lighting: Optional[str] = None,
    include_audio: bool = True,
) -> dict:
    """
    Core prompt crafting logic. Takes an idea and parameters,
    returns a structured prompt following LTX-2 best practices.

    This is a template-based approach. For more dynamic generation,
    integrate with Claude via the Agent SDK.
    """

    # Default values based on mood/style if not specified
    if not shot_type:
        shot_type = "cinematic medium shot"
    if not camera_movement:
        camera_movement = "slowly pushes in"
    if not lighting:
        lighting = "soft, natural lighting"
    if not style:
        style = "cinematic"

    # Build the prompt structure
    prompt_parts = []

    # 1. Shot establishment
    prompt_parts.append(f"A {shot_type}")

    # 2. Scene/subject (from user idea - this is where AI would expand)
    prompt_parts.append(f"of {idea}.")

    # 3. Atmosphere/lighting
    prompt_parts.append(f"The scene is bathed in {lighting}.")

    # 4. Camera movement
    prompt_parts.append(f"The camera {camera_movement}")

    # 5. Style marker
    style_desc = STYLE_MARKERS.get(style, f"{style} aesthetic")
    prompt_parts.append(f"{style_desc}.")

    # Combine into flowing paragraph
    raw_prompt = " ".join(prompt_parts)

    return {
        "prompt": raw_prompt,
        "note": "This is a basic template. For best results, use the full Agent SDK integration which leverages Claude to expand your idea with rich details.",
        "style_used": style,
        "tips": [
            "Add specific character details (age, clothing, features)",
            "Include action sequence (beginning → middle → end)",
            "Add audio layer (ambient sounds, dialogue)",
            "Convert any emotions to visible physical cues",
        ],
    }


def refine_prompt(existing_prompt: str) -> dict:
    """
    Analyze an existing prompt and suggest improvements.
    """
    issues = []
    suggestions = []

    # Check for common issues
    if not any(
        term in existing_prompt.lower()
        for term in ["shot", "camera", "frame", "close-up", "wide", "medium"]
    ):
        issues.append("Missing shot establishment")
        suggestions.append(
            "Add shot type: 'A cinematic close-up of...' or 'A wide establishing shot of...'"
        )

    if "feel" in existing_prompt.lower() or "seems" in existing_prompt.lower():
        issues.append("Internal emotional states detected")
        suggestions.append(
            "Replace 'feels sad' with visual cues like 'tears stream down her face'"
        )

    past_tense_indicators = ["walked", "looked", "turned", "said", "was ", "were "]
    if any(word in existing_prompt.lower() for word in past_tense_indicators):
        issues.append("Past tense detected")
        suggestions.append("Convert to present tense: 'walks', 'looks', 'turns'")

    if (
        "text" in existing_prompt.lower()
        or "sign" in existing_prompt.lower()
        or "logo" in existing_prompt.lower()
    ):
        issues.append("Text/logo reference detected")
        suggestions.append(
            "LTX-2 cannot render readable text. Remove or describe the effect without specific text."
        )

    if len(existing_prompt.split()) > 200:
        issues.append("Prompt may be too long")
        suggestions.append("Simplify to 4-8 sentences focusing on one main action")

    if not any(
        style in existing_prompt.lower()
        for style in ["aesthetic", "style", "cinematic", "noir", "animated"]
    ):
        issues.append("Missing style marker")
        suggestions.append(
            "End with a style marker: '...noir aesthetic with deep shadows and moody lighting.'"
        )

    return {
        "issues_found": len(issues),
        "issues": issues,
        "suggestions": suggestions,
        "original_prompt": existing_prompt,
    }


def get_examples(category: Optional[str] = None) -> list:
    """
    Return example prompts for learning/reference.
    """
    examples = [
        {
            "category": "horror",
            "title": "Space Horror - Shadow",
            "prompt": "A cinematic close-up on the astronaut's face through her helmet visor, her wide eyes darting frantically as red emergency lights strobe across her features. Sweat beads on her forehead and her breath fogs the glass in rapid, panicked bursts. The camera holds steady on her terrified expression as something shifts in the reflection of her visor — a dark mass, formless and wrong, sliding into frame behind her. She freezes. Her pupils dilate. The shape in the reflection grows larger, closer, though we hear nothing but her shallow, trembling breath. She mouths silently: 'Please.' A thin tendril of shadow creeps into the edge of the frame beside her helmet, curling like smoke but too deliberate, too aware. Her eyes squeeze shut. A single tear escapes, floating upward in zero gravity. Deep space horror aesthetic with claustrophobic framing and dread conveyed through reflection.",
        },
        {
            "category": "action",
            "title": "Monster Truck Chase",
            "prompt": "An action packed, cinematic shot of a monster truck driving fast towards the camera, the truck passes the camera as it pans left to follow the truck's reckless drive. Dust and motion blur surround the truck, handheld feel to the camera as it tries to track its ride into the distance. The truck then drifts and turns around, then drives back towards the camera until seen in extreme close up.",
        },
        {
            "category": "comedy",
            "title": "Frog Yoga",
            "prompt": "The camera opens in a calm, sunlit frog yoga studio. Warm morning light washes over the wooden floor as incense smoke drifts lazily in the air. The senior frog instructor sits cross-legged at the center, eyes closed, voice deep and calm. 'We are one with the pond.' All the frogs answer softly: 'Ommm...' The camera slowly pans to the side — one frog twitches, eyes darting. Suddenly its tongue snaps out, catching a fly mid-air. The master exhales slowly, still serene. 'But we do not chase the flies… not during class.' The guilty frog lowers its head in visible shame.",
        },
        {
            "category": "romantic",
            "title": "Cafe Meeting",
            "prompt": "A romantic medium shot of a young woman in her late 20s sitting alone at a cafe table by a rain-streaked window, reading a worn paperback book. Soft afternoon light diffuses through the cloudy sky. Steam rises from a coffee cup beside her. She looks up, and her eyes meet someone off-screen. A small, surprised smile appears on her face. The camera slowly pushes in as she tucks a strand of hair behind her ear, a slight blush coloring her cheeks. French cafe romance aesthetic with soft focus and warm muted tones.",
        },
        {
            "category": "scifi",
            "title": "Android Awakening",
            "prompt": "A cinematic extreme close-up of an android's eye flickering to life, the iris dilating as circuits illuminate beneath synthetic skin. The camera pulls back slowly to reveal the android sitting upright on a sterile lab table, examining its own hands with wonder and confusion. Harsh fluorescent lights hum overhead. It turns its head toward a rain-streaked window, seeing the world for the first time. A single tear of coolant rolls down its cheek. Blade Runner-inspired sci-fi aesthetic with blue and orange color grading.",
        },
    ]

    if category:
        return [e for e in examples if e["category"] == category.lower()]
    return examples


# ============================================================================
# AGENT SDK TOOL DEFINITIONS
# ============================================================================


# Tool handler functions for Agent SDK integration
async def handle_craft_prompt(args: dict) -> dict:
    """Handler for craft_ltx2_prompt tool"""
    result = craft_ltx2_prompt(
        idea=args.get("idea", ""),
        style=args.get("style"),
        mood=args.get("mood"),
        shot_type=args.get("shot_type"),
        camera_movement=args.get("camera_movement"),
        lighting=args.get("lighting"),
        include_audio=args.get("include_audio", True),
    )
    return {"content": [{"type": "text", "text": json.dumps(result, indent=2)}]}


async def handle_refine_prompt(args: dict) -> dict:
    """Handler for refine_prompt tool"""
    result = refine_prompt(args.get("prompt", ""))
    return {"content": [{"type": "text", "text": json.dumps(result, indent=2)}]}


async def handle_get_examples(args: dict) -> dict:
    """Handler for get_examples tool"""
    result = get_examples(args.get("category"))
    return {"content": [{"type": "text", "text": json.dumps(result, indent=2)}]}


async def handle_get_knowledge(args: dict) -> dict:
    """Handler for getting LTX-2 knowledge base"""
    topic = args.get("topic", "all")

    knowledge = {
        "anatomy": PROMPT_ANATOMY,
        "strengths": STRENGTHS,
        "limitations": LIMITATIONS,
        "camera": CAMERA_VOCABULARY,
        "lighting": LIGHTING_OPTIONS,
        "styles": STYLE_MARKERS,
        "emotions": EMOTION_TO_VISUAL,
    }

    if topic == "all":
        result = knowledge
    elif topic in knowledge:
        result = {topic: knowledge[topic]}
    else:
        result = {
            "error": f"Unknown topic: {topic}",
            "available": list(knowledge.keys()),
        }

    return {"content": [{"type": "text", "text": json.dumps(result, indent=2)}]}


# Tool definitions for SDK
LTX2_TOOL_DEFINITIONS = [
    {
        "name": "craft_ltx2_prompt",
        "description": "Create an expert LTX-2 video generation prompt from an idea. Applies cinematography, lighting, camera movement, and style expertise.",
        "input_schema": {
            "type": "object",
            "properties": {
                "idea": {
                    "type": "string",
                    "description": "The core scene idea (e.g., 'a robot discovering emotions in a rainy alley')",
                },
                "style": {
                    "type": "string",
                    "description": "Visual style: cinematic, noir, documentary, painterly, cyberpunk, anime, pixar",
                    "enum": [
                        "cinematic",
                        "noir",
                        "documentary",
                        "painterly",
                        "cyberpunk",
                        "anime",
                        "pixar",
                    ],
                },
                "mood": {
                    "type": "string",
                    "description": "Emotional tone: dramatic, peaceful, mysterious, joyful, melancholic, comedic, epic, intimate",
                },
                "shot_type": {
                    "type": "string",
                    "description": "Camera framing: extreme close-up, close-up, medium shot, wide shot, establishing shot",
                },
                "camera_movement": {
                    "type": "string",
                    "description": "How camera moves: push in, pull back, track, pan, tilt, crane, static, handheld, orbit",
                },
                "lighting": {
                    "type": "string",
                    "description": "Lighting style: golden hour, blue hour, neon, candlelight, harsh midday, backlit, overcast",
                },
                "include_audio": {
                    "type": "boolean",
                    "description": "Whether to include audio/dialogue suggestions",
                    "default": True,
                },
            },
            "required": ["idea"],
        },
        "handler": handle_craft_prompt,
    },
    {
        "name": "refine_ltx2_prompt",
        "description": "Analyze an existing LTX-2 prompt and suggest improvements based on best practices.",
        "input_schema": {
            "type": "object",
            "properties": {
                "prompt": {
                    "type": "string",
                    "description": "The existing prompt to analyze and improve",
                }
            },
            "required": ["prompt"],
        },
        "handler": handle_refine_prompt,
    },
    {
        "name": "get_ltx2_examples",
        "description": "Get example LTX-2 prompts for learning and reference.",
        "input_schema": {
            "type": "object",
            "properties": {
                "category": {
                    "type": "string",
                    "description": "Filter by category: horror, action, comedy, romantic, scifi (or omit for all)",
                    "enum": ["horror", "action", "comedy", "romantic", "scifi"],
                }
            },
        },
        "handler": handle_get_examples,
    },
    {
        "name": "get_ltx2_knowledge",
        "description": "Get LTX-2 prompting knowledge base - camera vocabulary, lighting options, style markers, etc.",
        "input_schema": {
            "type": "object",
            "properties": {
                "topic": {
                    "type": "string",
                    "description": "Knowledge topic: anatomy, strengths, limitations, camera, lighting, styles, emotions, or 'all'",
                    "default": "all",
                }
            },
        },
        "handler": handle_get_knowledge,
    },
]


# ============================================================================
# SDK INTEGRATION HELPERS
# ============================================================================


def create_ltx2_mcp_server():
    """
    Create an MCP server with LTX-2 prompting tools.

    Usage with Claude Agent SDK:
        from claude_agent_sdk import query, ClaudeAgentOptions
        from ltx2_prompting import create_ltx2_mcp_server

        ltx2_server = create_ltx2_mcp_server()

        async for msg in query(
            prompt="Create a horror video prompt about a haunted lighthouse",
            options=ClaudeAgentOptions(
                mcp_servers={"ltx2": ltx2_server},
                allowed_tools=["mcp__ltx2__craft_ltx2_prompt"]
            )
        ):
            print(msg)
    """
    try:
        from claude_agent_sdk import create_sdk_mcp_server, tool

        tools = []
        for tool_def in LTX2_TOOL_DEFINITIONS:
            t = tool(
                name=tool_def["name"],
                description=tool_def["description"],
                input_schema=tool_def["input_schema"],
                handler=tool_def["handler"],
            )
            tools.append(t)

        return create_sdk_mcp_server(
            name="ltx2-prompting", version="1.0.0", tools=tools
        )
    except ImportError:
        raise ImportError(
            "claude_agent_sdk not installed. Install with: pip install claude-agent-sdk"
        )


def get_system_prompt() -> str:
    """
    Get system prompt for LTX-2 prompting expertise.
    Use this when you want Claude to have full LTX-2 knowledge without tools.
    """
    return f"""You are an expert LTX-2 video prompt engineer. You craft professional prompts that produce stunning AI-generated videos.

{PROMPT_ANATOMY}

{STRENGTHS}

{LIMITATIONS}

When crafting prompts:
1. Start with shot establishment (e.g., "A cinematic close-up of...")
2. Set the scene with lighting and atmosphere
3. Describe action in present tense, flowing from beginning to end
4. Show emotions through physical cues, never internal states
5. Include camera movement that serves the story
6. Add audio layer (ambient sounds, dialogue in "quotes")
7. End with a clear style marker

Always output prompts as single flowing paragraphs, 4-8 sentences, ready to paste into LTX-2.
"""


# ============================================================================
# STANDALONE CLI
# ============================================================================


async def main():
    """CLI interface for testing"""
    import sys

    if len(sys.argv) < 2:
        print("LTX-2 Prompting Tool")
        print("=" * 50)
        print("\nUsage:")
        print("  python ltx2_prompting.py <idea>          - Craft a prompt")
        print("  python ltx2_prompting.py --refine <prompt> - Analyze a prompt")
        print("  python ltx2_prompting.py --examples [category] - Show examples")
        print("  python ltx2_prompting.py --knowledge [topic] - Show knowledge base")
        print("\nExamples:")
        print('  python ltx2_prompting.py "a robot in the rain"')
        print("  python ltx2_prompting.py --examples horror")
        print("  python ltx2_prompting.py --knowledge camera")
        return

    if sys.argv[1] == "--refine":
        prompt = " ".join(sys.argv[2:])
        result = refine_prompt(prompt)
        print(json.dumps(result, indent=2))

    elif sys.argv[1] == "--examples":
        category = sys.argv[2] if len(sys.argv) > 2 else None
        result = get_examples(category)
        print(json.dumps(result, indent=2))

    elif sys.argv[1] == "--knowledge":
        topic = sys.argv[2] if len(sys.argv) > 2 else "all"
        result = await handle_get_knowledge({"topic": topic})
        print(result["content"][0]["text"])

    else:
        idea = " ".join(sys.argv[1:])
        result = craft_ltx2_prompt(idea)
        print("\n" + "=" * 60)
        print("LTX-2 PROMPT (Basic Template)")
        print("=" * 60)
        print(f"\n{result['prompt']}\n")
        print("-" * 60)
        print(f"Note: {result['note']}")
        print("\nTips for improvement:")
        for tip in result["tips"]:
            print(f"  - {tip}")


if __name__ == "__main__":
    asyncio.run(main())
