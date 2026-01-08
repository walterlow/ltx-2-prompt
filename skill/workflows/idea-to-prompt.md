<workflow>
<name>Idea to LTX-2 Prompt</name>

<objective>
Transform a vague, rough, or incomplete idea into a fully realized LTX-2 video prompt. This workflow is for users who have a concept but aren't sure how to express it as a detailed prompt.
</objective>

<required_reading>
**Load these references:**
1. `references/prompt-anatomy.md` - To ensure all elements are covered
2. `references/categories.md` - To help user choose a style direction
3. `references/examples.md` - To show possibilities and inspire choices
</required_reading>

<process>

<step number="1" name="Capture the Seed">
**Accept whatever the user provides:**

The user might say:
- "Something with robots"
- "A sad scene in the rain"
- "Like that one shot from Blade Runner"
- "A cat doing something funny"
- "Epic fantasy battle vibes"

**Your job:** Extract the core elements present and identify what's missing.

**Parse for:**
- Subject (who/what)
- Setting (where)
- Action (what happens)
- Mood (how it feels)
- Style reference (if any)
</step>

<step number="2" name="Expand with Questions">
**Ask targeted questions to fill gaps. Only ask what's missing:**

<if_missing subject>
"Who or what is the main focus of this scene?
- A person? (describe them)
- An animal or creature?
- An object or vehicle?
- A landscape/environment itself?"
</if_missing>

<if_missing setting>
"Where does this take place?
- Interior or exterior?
- Time period? (modern, futuristic, historical)
- Specific location type? (city, nature, space, home)"
</if_missing>

<if_missing action>
"What's happening in this scene?
- Is the subject moving or still?
- Is something changing or being revealed?
- Is there an interaction or event?"
</if_missing>

<if_missing mood>
"What emotional tone are you going for?
- Tense and dramatic?
- Calm and peaceful?
- Eerie and unsettling?
- Exciting and energetic?
- Bittersweet or melancholic?"
</if_missing>

<if_missing style>
"What visual style appeals to you?
- Realistic/cinematic (like a film)
- Animated (2D, 3D, stop-motion)
- Stylized (cyberpunk, noir, painterly)
- Or a specific reference? (name a film, show, or artist)"
</if_missing>

**Keep questions conversational and offer examples to spark ideas.**
</step>

<step number="3" name="Generate Options">
**Based on user's input, propose 2-3 interpretations:**

"Based on your idea, here are some directions we could take:

**Option A: [Title]**
[Brief description of this interpretation - 2 sentences]
*Style: [style], Mood: [mood], Focus: [focus]*

**Option B: [Title]**
[Brief description of alternative interpretation - 2 sentences]
*Style: [style], Mood: [mood], Focus: [focus]*

**Option C: [Title]**
[Brief description of another angle - 2 sentences]
*Style: [style], Mood: [mood], Focus: [focus]*

Which direction resonates? Or take elements from multiple?"

**This helps users who aren't sure what they want by showing possibilities.**
</step>

<step number="4" name="Detail the Chosen Direction">
**Once user picks a direction, flesh out specifics:**

"Great choice! Let me add some details:

**The Shot:** [Propose specific shot type and camera movement]
**The Moment:** [Describe the specific moment we're capturing]
**The Atmosphere:** [Propose lighting and environmental details]
**The Sound:** [Suggest ambient audio or dialogue if relevant]

Does this capture what you're imagining? Anything you'd adjust?"
</step>

<step number="5" name="Construct the Prompt">
**Assemble all elements into final prompt:**

Follow the standard structure:
1. Shot establishment + camera movement
2. Subject with details
3. Setting and atmosphere
4. Action sequence (beginning → middle → end)
5. Audio layer (if applicable)
6. Style marker

**Output in code block, ready to use.**
</step>

<step number="6" name="Offer Variations">
**Provide alternatives for experimentation:**

"Here's your prompt! I've also created some variations you might try:

**Main Prompt:**
```
[Primary prompt]
```

**Variation - Different Camera:**
```
[Same scene, different camera approach]
```

**Variation - Different Mood:**
```
[Same scene, shifted emotional tone]
```

LTX-2 rewards experimentation, so try a few versions!"
</step>

</process>

<idea_expansion_examples>

<example>
**User says:** "something with rain"

**Expanded questions:**
- Who's in the rain? (person waiting, couple, someone running, empty street)
- Urban rain or nature rain? (city streets, forest, rooftop, window view)
- Mood? (romantic, melancholic, thriller tension, peaceful)

**Possible directions:**
- A: Film noir detective on wet city street, moody and mysterious
- B: Couple sharing umbrella, romantic and intimate  
- C: POV from inside car, rain on windshield, contemplative
</example>

<example>
**User says:** "robot"

**Expanded questions:**
- What kind of robot? (humanoid, industrial, cute companion, menacing)
- What's the robot doing? (waking up, working, discovering something, breaking down)
- Setting? (lab, home, wasteland, factory)
- Tone? (hopeful, sad, scary, funny)

**Possible directions:**
- A: Old robot in junkyard, powering on for the last time, bittersweet
- B: Sleek android looking in mirror, questioning identity, philosophical
- C: Clumsy helper robot making breakfast, comedic chaos
</example>

<example>
**User says:** "like Blade Runner"

**Extract the reference:**
- Neon-lit rain, urban dystopia, noir mood
- Cyberpunk aesthetic, high contrast
- Contemplative lone figure, melancholy

**Expanded questions:**
- What's your scene specifically? (street level, rooftop, interior, flying car)
- Who's the subject? (detective type, replicant, random citizen)
- What moment? (walking, waiting, discovery, confrontation)

**Possible directions:**
- A: Figure in trench coat, neon-reflected rain, looking up at massive billboard
- B: Interior ramen shop, steam rising, lone customer at counter
- C: Rooftop, city sprawl below, contemplating the lights
</example>

</idea_expansion_examples>

<success_criteria>
Idea-to-prompt transformation is complete when:
- [ ] Vague idea has been expanded with specific details
- [ ] User has chosen or approved a direction
- [ ] Full prompt contains all 6 essential elements
- [ ] Prompt matches user's original vision/intent
- [ ] Variations provided for experimentation
</success_criteria>

<anti_patterns>
**Avoid:**
- Making assumptions without checking - always offer options
- Overwhelming user with too many questions at once
- Ignoring style references the user provides
- Creating something completely different from their seed idea
- Being too literal - creative interpretation is valuable
</anti_patterns>

</workflow>
