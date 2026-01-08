---
name: ltx-2-prompting
description: Crafts expert LTX-2 video generation prompts that produce stunning AI videos. Use when creating video prompts, writing prompts for LTX, generating AI videos, or asking for help with video generation. Triggers include "LTX", "video prompt", "generate video", "AI video", "craft a prompt", "video generation", or any request involving text-to-video.
---

<objective>
Transform user ideas into expertly crafted LTX-2 video prompts that produce cinematic, visually stunning AI-generated videos. This skill encapsulates professional prompt engineering knowledge for the LTX-2 model, ensuring every prompt includes proper cinematography, visual details, action flow, and audio descriptions.
</objective>

<quick_start>
**Fast Mode** - User provides an idea, you output a complete prompt:

1. Read the user's scene description
2. Load `references/prompt-anatomy.md` for the 6 essential elements
3. Apply cinematography, visual style, and audio from references
4. Output a complete, ready-to-use prompt in a code block

**Example Input:** "a samurai in cherry blossom rain"

**Example Output:**
```
A cinematic wide shot of a lone samurai standing motionless in a traditional Japanese garden. Cherry blossom petals fall like pink snow around him, drifting slowly through warm afternoon light. He wears weathered armor, hand resting on his katana's hilt, eyes closed in meditation. The camera slowly pushes in as a gentle breeze stirs his robes and scatters more petals. He opens his eyes, draws his blade in one fluid motion, the steel catching sunlight. The camera tracks the arc of the blade as petals split in its path. Soft ambient wind and the whisper of falling blossoms fill the air. Painterly aesthetic with soft focus background and golden hour lighting.
```
</quick_start>

<essential_principles>

**The 6 Elements of Every LTX-2 Prompt:**

1. **Shot Establishment** - Cinematography terms (wide shot, close-up, tracking shot)
2. **Scene Setting** - Lighting, atmosphere, color palette, textures
3. **Action Flow** - Present tense, natural sequence from beginning to end
4. **Character Definition** - Age, clothing, physical details, emotions via visual cues
5. **Camera Movement** - When/how the view shifts, relationship to subject
6. **Audio Description** - Ambient sounds, music, dialogue in quotation marks

**Format Rules:**
- Single flowing paragraph (cohesive scene)
- Present tense verbs for all action
- 4-8 descriptive sentences
- Match detail level to shot scale (close-ups need more detail)
- End with style/aesthetic marker

**Critical Constraints (What LTX-2 Cannot Do Well):**
- NO readable text or logos
- NO complex physics (jumping, juggling, rapid chaotic motion)
- NO more than 2-3 characters in frame
- NO conflicting light sources
- AVOID internal emotions without visual cues ("she felt sad" → "tears well in her eyes")

</essential_principles>

<intake>
**When a user wants to create a video prompt, determine their mode:**

| User Says | Mode | Action |
|-----------|------|--------|
| Describes a scene directly | **Fast Mode** | Craft prompt immediately using references |
| "Help me create a prompt" | **Guided Mode** | Use `workflows/craft-new-prompt.md` |
| Pastes an existing prompt | **Refine Mode** | Use `workflows/refine-prompt.md` |
| Has a rough/vague idea | **Idea Mode** | Use `workflows/idea-to-prompt.md` |
| Wants multiple scenes | **Batch Mode** | Use `workflows/batch-prompts.md` |

**Default behavior:** If user provides ANY scene description, assume Fast Mode and output a complete prompt. Only use guided workflows if they explicitly ask for help or guidance.
</intake>

<routing>

| Signal | Workflow |
|--------|----------|
| Direct scene description, "create prompt for X" | Fast Mode (use references inline) |
| "Help me", "guide me", "step by step" | `workflows/craft-new-prompt.md` |
| "Improve this", "fix this", pastes existing prompt | `workflows/refine-prompt.md` |
| Vague idea, "I want something like...", uncertain | `workflows/idea-to-prompt.md` |
| "Multiple scenes", "sequence", "storyboard" | `workflows/batch-prompts.md` |

</routing>

<fast_mode_process>

**When user provides a scene idea, execute immediately:**

1. **Parse the idea** - Identify: subject, setting, mood, action, style hints

2. **Select cinematography** (from `references/cinematography.md`):
   - Shot scale: extreme close-up → establishing shot
   - Camera movement: static, dolly, track, pan, handheld
   - Film style: noir, documentary, epic, intimate

3. **Build visual atmosphere** (from `references/visual-style.md`):
   - Lighting: source, quality, color temperature
   - Atmosphere: fog, rain, particles, time of day
   - Textures and surfaces

4. **Craft the action sequence**:
   - Present tense, flowing narrative
   - Beginning → middle → end within the shot
   - Include subtle movements and reactions

5. **Add audio layer** (from `references/audio-dialogue.md`):
   - Ambient sounds
   - Music hints if appropriate
   - Dialogue in "quotation marks" with delivery style

6. **Apply style marker**:
   - End with aesthetic description
   - Reference film genre or visual style

7. **Validate against limitations** (from `references/strengths-limitations.md`):
   - No text/logos needed?
   - Physics reasonable?
   - Scene complexity manageable?
   - Lighting consistent?

8. **Output** the complete prompt in a code block, ready to paste into LTX-2

</fast_mode_process>

<output_format>

Always output prompts in this format:

```
[Complete prompt text here - single flowing paragraph, 4-8 sentences, ready to use]
```

**After the prompt, optionally include:**
- Brief note on style choices made
- Suggestions for variations
- Any warnings about potential issues

</output_format>

<style_quick_reference>

**Cinematic Styles:**
- `noir` - High contrast, shadows, moody
- `documentary` - Handheld, natural, observational  
- `epic` - Wide shots, sweeping, grandiose
- `intimate` - Close-ups, shallow DOF, personal
- `arthouse` - Experimental, artistic, unconventional

**Animation Styles:**
- `stop-motion` - Jerky, tactile, handcrafted
- `2D animation` - Flat, illustrated, animated
- `3D animation` - Rendered, Pixar-style
- `claymation` - Clay figures, textured

**Aesthetic Styles:**
- `painterly` - Soft edges, brush-stroke feel
- `cyberpunk` - Neon, rain, dystopian tech
- `surreal` - Dreamlike, impossible geometry
- `minimalist` - Clean, sparse, focused

</style_quick_reference>

<reference_index>

**Core Knowledge:**
- `references/prompt-anatomy.md` - The 6 essential elements in detail
- `references/strengths-limitations.md` - What LTX-2 does well vs. avoid

**Technical References:**
- `references/cinematography.md` - Shot types, camera movements, film terms
- `references/visual-style.md` - Lighting, colors, textures, atmosphere
- `references/audio-dialogue.md` - Sound design, voice, dialogue formatting
- `references/categories.md` - Animation, stylized, cinematic categories

**Learning:**
- `references/examples.md` - 15+ annotated example prompts

</reference_index>

<workflows_index>

| Workflow | Purpose |
|----------|---------|
| `workflows/craft-new-prompt.md` | Guided step-by-step prompt creation |
| `workflows/refine-prompt.md` | Improve or fix existing prompts |
| `workflows/idea-to-prompt.md` | Transform vague ideas into prompts |
| `workflows/batch-prompts.md` | Create multiple related scene prompts |

</workflows_index>

<success_criteria>
A prompt is complete when:
- [ ] Contains all 6 essential elements (shot, scene, action, character, camera, audio)
- [ ] Written in present tense as a flowing paragraph
- [ ] 4-8 sentences with appropriate detail density
- [ ] Ends with clear style/aesthetic marker
- [ ] Avoids all LTX-2 limitations (text, complex physics, overcrowding)
- [ ] Ready to paste directly into LTX-2 without modification
</success_criteria>
