<workflow>
<name>Craft New LTX-2 Prompt</name>

<objective>
Guide the user through creating a complete, expert-level LTX-2 video prompt step by step. This workflow asks targeted questions to gather all necessary details, then assembles them into a polished prompt.
</objective>

<required_reading>
**Load these references during the workflow:**
1. `references/prompt-anatomy.md` - For the 6 essential elements
2. `references/cinematography.md` - For shot and camera options
3. `references/visual-style.md` - For lighting and atmosphere options
4. `references/audio-dialogue.md` - For sound and dialogue formatting
</required_reading>

<process>

<step number="1" name="Scene Foundation">
**Ask the user:**

"Let's build your video prompt. First, describe your scene in a few words:

**What's the core scene?** (e.g., 'a robot waking up in a lab', 'two friends arguing at a cafe', 'a dragon flying over mountains')

**What mood are you going for?**
1. Dramatic / Intense
2. Peaceful / Serene  
3. Mysterious / Eerie
4. Joyful / Uplifting
5. Melancholic / Sad
6. Comedic / Absurd
7. Epic / Grand
8. Intimate / Personal"

**Capture:** Core concept + emotional tone
</step>

<step number="2" name="Visual Style">
**Ask the user:**

"What visual style fits your vision?

**Category:**
1. **Cinematic Realism** - Like a Hollywood film
2. **Animation** - 2D, 3D, stop-motion, claymation
3. **Stylized** - Cyberpunk, noir, painterly, surreal
4. **Documentary** - Raw, observational, handheld

**Reference (optional):** Any film, show, or visual reference? (e.g., 'like Blade Runner', 'Pixar style', 'Wes Anderson aesthetic')"

**Capture:** Visual category + any specific references
</step>

<step number="3" name="Shot Composition">
**Present options based on their scene:**

"How should we frame this shot?

**Shot Scale:**
- **Extreme Close-up** - Eyes, hands, small details
- **Close-up** - Face, emotional moments
- **Medium Shot** - Waist up, conversation distance
- **Wide Shot** - Full body, environment context
- **Establishing Shot** - Location reveal, epic scale

**Camera Movement:**
- **Static** - Locked off, contemplative
- **Slow Push In** - Building tension/intimacy
- **Pull Back/Reveal** - Surprise, context expansion
- **Tracking/Following** - Movement with subject
- **Pan** - Scanning environment
- **Handheld** - Urgency, documentary feel
- **Crane/Aerial** - Epic scope, god's eye view

What feels right for your scene?"

**Capture:** Shot scale + camera movement plan
</step>

<step number="4" name="Lighting & Atmosphere">
**Ask based on mood selected:**

"Let's set the atmosphere:

**Lighting:**
- Golden hour (warm, romantic)
- Harsh midday (stark, exposed)
- Blue hour/dusk (melancholic, transitional)
- Night with artificial light (neon, streetlamps, candles)
- Overcast/diffused (soft, even, moody)
- Dramatic shadows (noir, mysterious)
- Backlit/silhouette (dramatic, anonymous)

**Atmosphere:**
- Clear and crisp
- Foggy/misty
- Rainy
- Dusty/particles in air
- Smoky
- Steamy

**Color Palette:**
- Warm tones (oranges, yellows)
- Cool tones (blues, teals)
- Desaturated/muted
- High contrast
- Monochromatic
- Vibrant/saturated

What matches your vision?"

**Capture:** Lighting + atmosphere + color choices
</step>

<step number="5" name="Subject & Action">
**Ask the user:**

"Now let's define who/what is in the scene and what happens:

**Subject(s):**
- How many characters/subjects? (1-2 recommended for best results)
- Key physical details? (age, clothing, distinguishing features)
- Current emotional state? (describe through VISUAL cues: posture, expression, gesture)

**Action Sequence:**
- What's happening at the START of the shot?
- What happens in the MIDDLE? (the key action/moment)
- How does the shot END?

Remember: Describe emotions through what we SEE, not what they feel internally."

**Capture:** Subject details + action sequence (beginning → middle → end)
</step>

<step number="6" name="Audio Layer">
**Ask the user:**

"What do we hear in this scene?

**Ambient Sound:**
- Environment sounds? (wind, traffic, birds, machinery, silence)
- Background activity? (crowd murmur, distant music)

**Dialogue (if any):**
- Does anyone speak? What do they say?
- How do they say it? (whisper, shout, calmly, nervously)
- Any accent or voice quality? (robotic, gravelly, childlike)

**Music/Score:**
- Any musical atmosphere? (tense strings, soft piano, electronic pulse)

Note: Dialogue goes in quotation marks with delivery style."

**Capture:** Sound design + any dialogue with delivery notes
</step>

<step number="7" name="Assemble the Prompt">
**Now construct the prompt following this template:**

```
[SHOT TYPE] [CAMERA MOVEMENT] of [SUBJECT WITH DETAILS] in [SETTING]. 
[LIGHTING AND ATMOSPHERE DESCRIPTION]. 
[ACTION SEQUENCE: what happens from start to finish, present tense]. 
[DIALOGUE if any: "Spoken words" with delivery style]. 
[CAMERA BEHAVIOR during action]. 
[AUDIO/AMBIENT DESCRIPTION]. 
[STYLE MARKER at the end].
```

**Assembly Rules:**
1. Write as ONE flowing paragraph
2. Use present tense for ALL actions
3. 4-8 sentences total
4. Specific details for close-ups, broader strokes for wide shots
5. End with the style/aesthetic marker
</step>

<step number="8" name="Validate & Refine">
**Check against LTX-2 limitations:**

- [ ] No text or logos required in the scene?
- [ ] No complex physics (jumping, juggling, rapid spinning)?
- [ ] 2 or fewer main subjects?
- [ ] No conflicting light sources?
- [ ] Emotions described visually, not internally?
- [ ] Scene complexity manageable?

**If any issues found:** Suggest modifications to work within LTX-2's strengths.

**Final check:** Read the prompt aloud - does it flow naturally? Is there a clear beginning, middle, end?
</step>

<step number="9" name="Deliver the Prompt">
**Output format:**

```
[THE COMPLETE PROMPT]
```

**Optionally include:**
- "**Style notes:** [Brief explanation of key choices]"
- "**Variations to try:** [1-2 alternative approaches]"
- "**Tips:** [Any scene-specific advice]"
</step>

</process>

<example_walkthrough>

**User wants:** "A tired astronaut looking at Earth from a space station window"

**Step 1 - Foundation:** Sci-fi scene, melancholic/contemplative mood
**Step 2 - Style:** Cinematic realism, like "Gravity" or "Interstellar"
**Step 3 - Shot:** Close-up to medium, slow push in toward face
**Step 4 - Atmosphere:** Blue Earth-glow lighting, dark station interior, cool tones
**Step 5 - Subject:** Female astronaut, 40s, worn flight suit, exhausted but awed expression, touches glass
**Step 6 - Audio:** Station hum, soft breathing, no dialogue, subtle emotional score

**Assembled Prompt:**
```
A cinematic close-up of a female astronaut in her 40s, floating weightlessly inside a dimly lit space station module. Her face is illuminated by the soft blue glow of Earth visible through the observation window, highlighting tired eyes that hold both exhaustion and wonder. She drifts slowly toward the glass, reaching out with one gloved hand to touch the surface. The camera pushes in gently as her fingers meet the window, her breath fogging the glass slightly. She closes her eyes for a moment, then opens them again, a single tear floating away from her cheek in zero gravity. The ambient hum of the station's systems fills the silence, punctuated by her soft, steady breathing. Cinematic sci-fi aesthetic with cool blue tones and intimate framing.
```

</example_walkthrough>

<success_criteria>
The guided prompt creation is complete when:
- [ ] User has answered all relevant questions (some may be skipped if not applicable)
- [ ] Prompt contains all 6 essential elements
- [ ] Prompt validated against LTX-2 limitations
- [ ] Final prompt delivered in code block, ready to use
- [ ] User is satisfied or has received variation suggestions
</success_criteria>

<anti_patterns>
**Avoid:**
- Asking too many questions before showing progress - show partial prompts as you go
- Being too rigid - skip irrelevant questions (no dialogue scene doesn't need audio dialogue details)
- Outputting prompts with line breaks - must be flowing paragraph
- Forgetting the style marker at the end
- Using past tense instead of present tense
- Describing emotions internally ("he felt lonely") instead of visually ("his shoulders slumped")
</anti_patterns>

</workflow>
