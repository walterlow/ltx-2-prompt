<workflow>
<name>Batch Prompts for Sequences</name>

<objective>
Create multiple related LTX-2 prompts that work together as a sequence or storyboard. This workflow maintains visual consistency across scenes while varying the action, shots, and moments.
</objective>

<required_reading>
**Load these references:**
1. `references/prompt-anatomy.md` - For consistent element structure
2. `references/cinematography.md` - For shot variety and coverage
3. `references/examples.md` - For multi-scene inspiration
</required_reading>

<process>

<step number="1" name="Understand the Sequence">
**Ask the user about their project:**

"Tell me about your sequence:

**What's the story/concept?**
- What happens across these scenes?
- How many scenes do you need? (3-5 recommended for best results)

**What needs to stay consistent?**
- Same character(s)?
- Same location?
- Same visual style?
- Same time of day/lighting?

**What changes between scenes?**
- Different actions/moments?
- Camera angles/shots?
- Progression of story/emotion?"
</step>

<step number="2" name="Define the Constants">
**Establish the visual anchors that persist across all prompts:**

**Lock in:**
- Character description (exact wording to reuse)
- Location description (exact wording to reuse)
- Style marker (exact wording to reuse)
- Color palette/lighting (consistent descriptors)
- Time period/setting

**Create a "consistency block" that appears in every prompt:**

```
[CHARACTER BLOCK]: "a woman in her 30s with short dark hair, wearing a red leather jacket"

[SETTING BLOCK]: "inside a dimly lit Tokyo jazz bar, neon signs visible through rain-streaked windows"

[STYLE BLOCK]: "neo-noir aesthetic with deep shadows and cyan-magenta color grading"
```

**These blocks get inserted into each prompt to maintain visual coherence.**
</step>

<step number="3" name="Plan the Shot Coverage">
**Design variety in framing to create cinematic coverage:**

For a typical 3-5 scene sequence:

| Scene | Shot Type | Purpose |
|-------|-----------|---------|
| 1 | Wide/Establishing | Set the scene, show location |
| 2 | Medium | Show character in context |
| 3 | Close-up | Emotional beat, key moment |
| 4 | Reaction/Cutaway | Different angle or response |
| 5 | Wide or Moving | Resolution, departure |

**Suggest coverage to user:**

"For a [N]-scene sequence, I recommend:
1. [Shot type] - [What it captures]
2. [Shot type] - [What it captures]
3. [Shot type] - [What it captures]

This gives you [rationale]. Want to adjust?"
</step>

<step number="4" name="Map the Action Beats">
**Break the story into distinct moments:**

"Let's map what happens in each scene:

**Scene 1:** [Starting state/setup]
**Scene 2:** [Development/action]
**Scene 3:** [Turning point/climax]
**Scene 4:** [Reaction/consequence]
**Scene 5:** [Resolution/ending]

Each scene should be a SINGLE moment that LTX-2 can render well - not multiple actions."
</step>

<step number="5" name="Generate the Prompts">
**Create each prompt using the consistency blocks + unique elements:**

For each scene:
1. Insert consistency blocks (character, setting, style)
2. Add unique shot type and camera movement
3. Add unique action for this moment
4. Add unique audio/dialogue if applicable
5. Keep all prompts same approximate length

**Maintain parallel structure across prompts for consistency.**
</step>

<step number="6" name="Deliver the Sequence">
**Output format:**

---

**SEQUENCE: [Title]**

**Consistency Elements:**
- Character: [description]
- Setting: [description]  
- Style: [description]

---

**SCENE 1: [Title/Beat]**
*[Shot type, purpose]*
```
[Complete prompt]
```

---

**SCENE 2: [Title/Beat]**
*[Shot type, purpose]*
```
[Complete prompt]
```

---

**SCENE 3: [Title/Beat]**
*[Shot type, purpose]*
```
[Complete prompt]
```

---

[Continue for all scenes]

---

**Sequence Notes:**
- [Any tips for generating these in order]
- [Suggestions for transitions]
- [Things to watch for in output]

</step>

</process>

<sequence_templates>

<template name="conversation">
**2-3 people talking - classic coverage:**
1. Two-shot/wide - Both characters in frame, establishing the scene
2. Over-shoulder A - Focus on Character B speaking
3. Close-up A - Character A's reaction
4. Over-shoulder B - Focus on Character A responding
5. Two-shot - Resolution/ending beat
</template>

<template name="arrival">
**Character enters a location:**
1. Establishing - The location itself, empty or waiting
2. Medium - Character approaches/enters
3. POV/Reaction - What they see
4. Close-up - Their emotional response
5. Wide - Character in the new space
</template>

<template name="transformation">
**Something changes:**
1. Before - Subject in original state
2. Catalyst - The moment of change begins
3. Process - Transformation happening
4. After - Subject in new state
5. Reaction - Response to the change
</template>

<template name="chase_action">
**Movement/pursuit sequence:**
1. Wide - Establishes the chase/movement
2. Tracking - Following the subject
3. Close-up - Subject's face/determination
4. Obstacle - Challenge or turning point
5. Resolution - Escape/catch/conclusion
</template>

<template name="emotional_arc">
**Character emotional journey:**
1. Starting state - Character's initial emotion
2. Trigger - Something happens to change it
3. Peak emotion - Height of feeling
4. Processing - Character dealing with it
5. New state - Where they end up emotionally
</template>

</sequence_templates>

<consistency_tips>

**For visual consistency across generations:**

1. **Use identical character descriptions** - Same age, same clothing, same distinguishing features
2. **Lock lighting conditions** - All scenes same time of day, same light quality
3. **Repeat key environment details** - Same props, textures, color palette
4. **Use same style marker** - Identical aesthetic description at end of each prompt
5. **Maintain color palette** - Explicitly state colors in every prompt
6. **Keep complexity similar** - Don't have one simple scene and one complex

**Example consistency block:**

```
Consistent across all scenes:
- "a man in his 50s with gray stubble and tired eyes, wearing a rumpled brown suit"
- "inside a cramped detective's office, venetian blinds casting striped shadows"
- "1940s film noir aesthetic with high contrast black and white, dramatic shadows"
```

</consistency_tips>

<success_criteria>
Batch prompt creation is complete when:
- [ ] Story/sequence broken into distinct, generatable moments
- [ ] Consistency blocks defined for character/setting/style
- [ ] Shot variety provides good coverage
- [ ] Each prompt is self-contained but visually connected
- [ ] All prompts roughly same length and complexity
- [ ] User has clear sequence ready to generate
</success_criteria>

<anti_patterns>
**Avoid:**
- Scenes that require continuity (character in exact same pose between shots)
- Too many characters (stick to 1-2 for consistency)
- Varying complexity wildly between scenes
- Forgetting to repeat consistency elements in each prompt
- Scenes that are too long/complex for single generation
</anti_patterns>

</workflow>
