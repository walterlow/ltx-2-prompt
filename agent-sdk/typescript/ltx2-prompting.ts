/**
 * LTX-2 Prompting Agent SDK Tool (TypeScript)
 * 
 * A Claude Agent SDK tool for crafting expert LTX-2 video generation prompts.
 * Can be used standalone or integrated into larger agent applications.
 * 
 * @example
 * ```typescript
 * import { createLtx2McpServer, ltx2Tools } from './ltx2-prompting';
 * import { query } from '@anthropic-ai/claude-agent-sdk';
 * 
 * const ltx2 = createLtx2McpServer();
 * 
 * for await (const msg of query({
 *   prompt: "Create a horror video prompt about a haunted lighthouse",
 *   options: { mcpServers: { ltx2 } }
 * })) {
 *   console.log(msg);
 * }
 * ```
 */

import { z } from 'zod';

// ============================================================================
// KNOWLEDGE BASE - Core prompting expertise embedded in the tool
// ============================================================================

export const PROMPT_ANATOMY = `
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
`;

export const STRENGTHS = `
LTX-2 Excels At:
- Cinematic compositions (wide, medium, close-up shots)
- Emotive human moments (single-subject emotions, gestures)
- Atmosphere & setting (fog, mist, golden hour, rain)
- Clean camera language ("slow dolly in", "handheld tracking")
- Stylized aesthetics (painterly, noir, pixelated)
- Lighting and mood control
- Voice/dialogue in various languages
`;

export const LIMITATIONS = `
LTX-2 Limitations - AVOID:
- Text and logos (cannot render readable text)
- Complex physics (jumping, juggling, rapid chaotic motion)
- More than 2-3 characters in active focus
- Conflicting/unmotivated light sources
- Internal emotional states without visual cues ("she felt sad")
- Over-complicated prompts (keep to 4-8 sentences)
`;

export const CAMERA_VOCABULARY: Record<string, string> = {
  push_in: "Camera moves toward subject - builds tension/intimacy",
  pull_back: "Camera moves away - reveals context, creates distance",
  track: "Camera moves alongside subject - journey, movement",
  pan: "Camera rotates horizontally - surveys space, reveals",
  tilt: "Camera rotates vertically - shows height, scale",
  crane: "Camera rises or descends - perspective shift, epic scope",
  static: "Camera doesn't move - contemplation, stability",
  handheld: "Slight natural movement - urgency, documentary feel",
  orbit: "Camera circles subject - emphasis, examination"
};

export const LIGHTING_OPTIONS: Record<string, string> = {
  golden_hour: "Warm, soft, romantic, nostalgic",
  blue_hour: "Cool, melancholic, transitional",
  harsh_midday: "Stark, exposed, unflattering",
  neon: "Urban, cyberpunk, artificial",
  candlelight: "Intimate, flickering, warm",
  backlit: "Silhouette, dramatic, mysterious",
  overcast: "Soft, diffused, somber"
};

export const STYLE_MARKERS: Record<string, string> = {
  cinematic: "Film-quality, professional framing",
  noir: "High contrast, shadows, moody",
  documentary: "Handheld, natural, observational",
  painterly: "Soft edges, artistic, brush-stroke feel",
  cyberpunk: "Neon, rain, dystopian tech",
  anime: "Japanese animation style",
  pixar: "3D animated, expressive, polished"
};

export const EMOTION_TO_VISUAL: Record<string, string> = {
  sad: "tears streaming down cheeks, shoulders slumped, downcast eyes",
  happy: "wide smile spreading across face, eyes crinkling with joy",
  angry: "jaw clenching, fists tightening, nostrils flaring",
  scared: "wide eyes, backing away slowly, trembling hands",
  nervous: "darting eyes, wringing hands, shifting weight",
  tired: "heavy eyelids, slow movements, dark circles under eyes",
  confused: "furrowed brow, tilted head, uncertain stance",
  determined: "set jaw, focused gaze, forward lean"
};

// ============================================================================
// TYPE DEFINITIONS
// ============================================================================

export interface CraftPromptArgs {
  idea: string;
  style?: 'cinematic' | 'noir' | 'documentary' | 'painterly' | 'cyberpunk' | 'anime' | 'pixar';
  mood?: string;
  shotType?: string;
  cameraMovement?: string;
  lighting?: string;
  includeAudio?: boolean;
}

export interface CraftPromptResult {
  prompt: string;
  note: string;
  styleUsed: string;
  tips: string[];
}

export interface RefinePromptResult {
  issuesFound: number;
  issues: string[];
  suggestions: string[];
  originalPrompt: string;
}

export interface PromptExample {
  category: string;
  title: string;
  prompt: string;
}

// ============================================================================
// CORE PROMPT GENERATION LOGIC
// ============================================================================

/**
 * Core prompt crafting logic. Takes an idea and parameters,
 * returns a structured prompt following LTX-2 best practices.
 */
export function craftLtx2Prompt(args: CraftPromptArgs): CraftPromptResult {
  const {
    idea,
    style = 'cinematic',
    shotType = 'cinematic medium shot',
    cameraMovement = 'slowly pushes in',
    lighting = 'soft, natural lighting'
  } = args;

  // Build the prompt structure
  const promptParts: string[] = [];

  // 1. Shot establishment
  promptParts.push(`A ${shotType}`);

  // 2. Scene/subject
  promptParts.push(`of ${idea}.`);

  // 3. Atmosphere/lighting
  promptParts.push(`The scene is bathed in ${lighting}.`);

  // 4. Camera movement
  promptParts.push(`The camera ${cameraMovement}.`);

  // 5. Style marker
  const styleDesc = STYLE_MARKERS[style] || `${style} aesthetic`;
  promptParts.push(`${styleDesc}.`);

  // Combine into flowing paragraph
  const rawPrompt = promptParts.join(' ');

  return {
    prompt: rawPrompt,
    note: "This is a basic template. For best results, use the full Agent SDK integration which leverages Claude to expand your idea with rich details.",
    styleUsed: style,
    tips: [
      "Add specific character details (age, clothing, features)",
      "Include action sequence (beginning → middle → end)",
      "Add audio layer (ambient sounds, dialogue)",
      "Convert any emotions to visible physical cues"
    ]
  };
}

/**
 * Analyze an existing prompt and suggest improvements.
 */
export function refinePrompt(existingPrompt: string): RefinePromptResult {
  const issues: string[] = [];
  const suggestions: string[] = [];

  // Check for common issues
  const shotTerms = ['shot', 'camera', 'frame', 'close-up', 'wide', 'medium'];
  if (!shotTerms.some(term => existingPrompt.toLowerCase().includes(term))) {
    issues.push("Missing shot establishment");
    suggestions.push("Add shot type: 'A cinematic close-up of...' or 'A wide establishing shot of...'");
  }

  if (existingPrompt.toLowerCase().includes('feel') || existingPrompt.toLowerCase().includes('seems')) {
    issues.push("Internal emotional states detected");
    suggestions.push("Replace 'feels sad' with visual cues like 'tears stream down her face'");
  }

  const pastTenseIndicators = ['walked', 'looked', 'turned', 'said', 'was ', 'were '];
  if (pastTenseIndicators.some(word => existingPrompt.toLowerCase().includes(word))) {
    issues.push("Past tense detected");
    suggestions.push("Convert to present tense: 'walks', 'looks', 'turns'");
  }

  if (['text', 'sign', 'logo'].some(word => existingPrompt.toLowerCase().includes(word))) {
    issues.push("Text/logo reference detected");
    suggestions.push("LTX-2 cannot render readable text. Remove or describe the effect without specific text.");
  }

  if (existingPrompt.split(' ').length > 200) {
    issues.push("Prompt may be too long");
    suggestions.push("Simplify to 4-8 sentences focusing on one main action");
  }

  const styleTerms = ['aesthetic', 'style', 'cinematic', 'noir', 'animated'];
  if (!styleTerms.some(term => existingPrompt.toLowerCase().includes(term))) {
    issues.push("Missing style marker");
    suggestions.push("End with a style marker: '...noir aesthetic with deep shadows and moody lighting.'");
  }

  return {
    issuesFound: issues.length,
    issues,
    suggestions,
    originalPrompt: existingPrompt
  };
}

/**
 * Return example prompts for learning/reference.
 */
export function getExamples(category?: string): PromptExample[] {
  const examples: PromptExample[] = [
    {
      category: "horror",
      title: "Space Horror - Shadow",
      prompt: "A cinematic close-up on the astronaut's face through her helmet visor, her wide eyes darting frantically as red emergency lights strobe across her features. Sweat beads on her forehead and her breath fogs the glass in rapid, panicked bursts. The camera holds steady on her terrified expression as something shifts in the reflection of her visor — a dark mass, formless and wrong, sliding into frame behind her. She freezes. Her pupils dilate. The shape in the reflection grows larger, closer, though we hear nothing but her shallow, trembling breath. Deep space horror aesthetic with claustrophobic framing."
    },
    {
      category: "action",
      title: "Monster Truck Chase",
      prompt: "An action packed, cinematic shot of a monster truck driving fast towards the camera, the truck passes the camera as it pans left to follow the truck's reckless drive. Dust and motion blur surround the truck, handheld feel to the camera as it tries to track its ride into the distance."
    },
    {
      category: "comedy",
      title: "Frog Yoga",
      prompt: "The camera opens in a calm, sunlit frog yoga studio. Warm morning light washes over the wooden floor as incense smoke drifts lazily in the air. The senior frog instructor sits cross-legged at the center, eyes closed, voice deep and calm. 'We are one with the pond.' All the frogs answer softly: 'Ommm...' The camera slowly pans to the side — one frog twitches, eyes darting. Suddenly its tongue snaps out, catching a fly mid-air."
    },
    {
      category: "romantic",
      title: "Cafe Meeting",
      prompt: "A romantic medium shot of a young woman in her late 20s sitting alone at a cafe table by a rain-streaked window, reading a worn paperback book. Soft afternoon light diffuses through the cloudy sky. Steam rises from a coffee cup beside her. She looks up, and her eyes meet someone off-screen. A small, surprised smile appears on her face. French cafe romance aesthetic with soft focus and warm muted tones."
    },
    {
      category: "scifi",
      title: "Android Awakening",
      prompt: "A cinematic extreme close-up of an android's eye flickering to life, the iris dilating as circuits illuminate beneath synthetic skin. The camera pulls back slowly to reveal the android sitting upright on a sterile lab table, examining its own hands with wonder and confusion. Blade Runner-inspired sci-fi aesthetic with blue and orange color grading."
    }
  ];

  if (category) {
    return examples.filter(e => e.category === category.toLowerCase());
  }
  return examples;
}

// ============================================================================
// ZOD SCHEMAS FOR AGENT SDK
// ============================================================================

export const CraftPromptSchema = z.object({
  idea: z.string().describe("The core scene idea (e.g., 'a robot discovering emotions in a rainy alley')"),
  style: z.enum(['cinematic', 'noir', 'documentary', 'painterly', 'cyberpunk', 'anime', 'pixar'])
    .optional()
    .describe("Visual style"),
  mood: z.string().optional().describe("Emotional tone: dramatic, peaceful, mysterious, joyful, melancholic, comedic, epic, intimate"),
  shotType: z.string().optional().describe("Camera framing: extreme close-up, close-up, medium shot, wide shot, establishing shot"),
  cameraMovement: z.string().optional().describe("How camera moves: push in, pull back, track, pan, tilt, crane, static, handheld, orbit"),
  lighting: z.string().optional().describe("Lighting style: golden hour, blue hour, neon, candlelight, harsh midday, backlit, overcast"),
  includeAudio: z.boolean().optional().default(true).describe("Whether to include audio/dialogue suggestions")
});

export const RefinePromptSchema = z.object({
  prompt: z.string().describe("The existing prompt to analyze and improve")
});

export const GetExamplesSchema = z.object({
  category: z.enum(['horror', 'action', 'comedy', 'romantic', 'scifi'])
    .optional()
    .describe("Filter by category (or omit for all)")
});

export const GetKnowledgeSchema = z.object({
  topic: z.enum(['anatomy', 'strengths', 'limitations', 'camera', 'lighting', 'styles', 'emotions', 'all'])
    .optional()
    .default('all')
    .describe("Knowledge topic to retrieve")
});

// ============================================================================
// AGENT SDK TOOL HANDLERS
// ============================================================================

export async function handleCraftPrompt(args: z.infer<typeof CraftPromptSchema>) {
  const result = craftLtx2Prompt(args);
  return {
    content: [{
      type: "text" as const,
      text: JSON.stringify(result, null, 2)
    }]
  };
}

export async function handleRefinePrompt(args: z.infer<typeof RefinePromptSchema>) {
  const result = refinePrompt(args.prompt);
  return {
    content: [{
      type: "text" as const,
      text: JSON.stringify(result, null, 2)
    }]
  };
}

export async function handleGetExamples(args: z.infer<typeof GetExamplesSchema>) {
  const result = getExamples(args.category);
  return {
    content: [{
      type: "text" as const,
      text: JSON.stringify(result, null, 2)
    }]
  };
}

export async function handleGetKnowledge(args: z.infer<typeof GetKnowledgeSchema>) {
  const knowledge: Record<string, unknown> = {
    anatomy: PROMPT_ANATOMY,
    strengths: STRENGTHS,
    limitations: LIMITATIONS,
    camera: CAMERA_VOCABULARY,
    lighting: LIGHTING_OPTIONS,
    styles: STYLE_MARKERS,
    emotions: EMOTION_TO_VISUAL
  };

  const topic = args.topic || 'all';
  const result = topic === 'all' ? knowledge : { [topic]: knowledge[topic] };

  return {
    content: [{
      type: "text" as const,
      text: JSON.stringify(result, null, 2)
    }]
  };
}

// ============================================================================
// SDK INTEGRATION
// ============================================================================

/**
 * Create an MCP server with LTX-2 prompting tools.
 * 
 * @example
 * ```typescript
 * import { query } from '@anthropic-ai/claude-agent-sdk';
 * import { createLtx2McpServer } from './ltx2-prompting';
 * 
 * const ltx2 = createLtx2McpServer();
 * 
 * for await (const msg of query({
 *   prompt: "Create a horror video prompt",
 *   options: {
 *     mcpServers: { ltx2 },
 *     allowedTools: ["mcp__ltx2__craft_ltx2_prompt"]
 *   }
 * })) {
 *   console.log(msg);
 * }
 * ```
 */
export function createLtx2McpServer() {
  // Dynamic import to avoid requiring SDK at module load
  return import('@anthropic-ai/claude-agent-sdk').then(({ tool, createSdkMcpServer }) => {
    const tools = [
      tool({
        name: "craft_ltx2_prompt",
        description: "Create an expert LTX-2 video generation prompt from an idea. Applies cinematography, lighting, camera movement, and style expertise.",
        inputSchema: CraftPromptSchema,
        handler: handleCraftPrompt
      }),
      tool({
        name: "refine_ltx2_prompt",
        description: "Analyze an existing LTX-2 prompt and suggest improvements based on best practices.",
        inputSchema: RefinePromptSchema,
        handler: handleRefinePrompt
      }),
      tool({
        name: "get_ltx2_examples",
        description: "Get example LTX-2 prompts for learning and reference.",
        inputSchema: GetExamplesSchema,
        handler: handleGetExamples
      }),
      tool({
        name: "get_ltx2_knowledge",
        description: "Get LTX-2 prompting knowledge base - camera vocabulary, lighting options, style markers, etc.",
        inputSchema: GetKnowledgeSchema,
        handler: handleGetKnowledge
      })
    ];

    return createSdkMcpServer({
      name: "ltx2-prompting",
      version: "1.0.0",
      tools
    });
  });
}

/**
 * Get system prompt for LTX-2 prompting expertise.
 * Use this when you want Claude to have full LTX-2 knowledge without tools.
 */
export function getSystemPrompt(): string {
  return `You are an expert LTX-2 video prompt engineer. You craft professional prompts that produce stunning AI-generated videos.

${PROMPT_ANATOMY}

${STRENGTHS}

${LIMITATIONS}

When crafting prompts:
1. Start with shot establishment (e.g., "A cinematic close-up of...")
2. Set the scene with lighting and atmosphere
3. Describe action in present tense, flowing from beginning to end
4. Show emotions through physical cues, never internal states
5. Include camera movement that serves the story
6. Add audio layer (ambient sounds, dialogue in "quotes")
7. End with a clear style marker

Always output prompts as single flowing paragraphs, 4-8 sentences, ready to paste into LTX-2.
`;
}

// ============================================================================
// EXPORTS FOR DIFFERENT USE CASES
// ============================================================================

export const ltx2Tools = {
  craftPrompt: craftLtx2Prompt,
  refinePrompt,
  getExamples,
  knowledge: {
    anatomy: PROMPT_ANATOMY,
    strengths: STRENGTHS,
    limitations: LIMITATIONS,
    camera: CAMERA_VOCABULARY,
    lighting: LIGHTING_OPTIONS,
    styles: STYLE_MARKERS,
    emotions: EMOTION_TO_VISUAL
  }
};

export default {
  createLtx2McpServer,
  getSystemPrompt,
  ltx2Tools,
  // Schemas for external use
  schemas: {
    CraftPromptSchema,
    RefinePromptSchema,
    GetExamplesSchema,
    GetKnowledgeSchema
  }
};
