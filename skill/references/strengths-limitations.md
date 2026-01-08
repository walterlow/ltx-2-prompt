<reference>
<name>LTX-2 Strengths and Limitations</name>

<overview>
Understanding what LTX-2 does well and what it struggles with helps you write prompts that produce consistent, high-quality results. This reference guides you toward the model's strengths and away from its limitations.
</overview>

<strengths>

<strength name="Cinematic Compositions">
**What it does well:**
- Wide, medium, and close-up shots with professional framing
- Thoughtful lighting with clear sources
- Shallow depth of field for focus
- Natural motion and movement
- Film-quality visual language

**Lean into this by:**
- Using specific cinematography terms
- Describing lighting sources and quality
- Requesting depth of field effects
- Specifying shot scales precisely

**Example maximizing this strength:**
"A cinematic close-up with shallow depth of field, soft rim light outlining her profile, the background a bokeh blur of city lights. The camera slowly pushes in as she turns toward the lens."
</strength>

<strength name="Emotive Human Moments">
**What it does well:**
- Single-subject emotional expressions
- Subtle facial nuances
- Meaningful gestures
- Body language and posture
- Natural human movement

**Lean into this by:**
- Focusing on one character at a time
- Describing physical manifestations of emotion
- Including small, subtle movements
- Giving faces time on screen

**Example maximizing this strength:**
"A close-up of a young man receiving unexpected news. His expression shifts from confusion to realization to joy - eyebrows rising, lips parting, then spreading into a wide smile. Tears begin to well in his eyes as he brings his hands to his face."
</strength>

<strength name="Atmosphere and Setting">
**What it does well:**
- Weather effects (fog, mist, rain)
- Golden hour and magic hour lighting
- Soft shadows and ambient lighting
- Environmental particles (dust, snow, steam)
- Reflections on wet surfaces

**Lean into this by:**
- Describing specific atmospheric conditions
- Using weather as mood enhancer
- Including particle effects
- Specifying time of day lighting

**Example maximizing this strength:**
"Thick fog drifts through an empty train station platform at dawn. Golden light breaks through in shafts, catching dust particles floating in the air. Puddles from overnight rain reflect the warm glow. Steam rises from a coffee cup on a bench."
</strength>

<strength name="Clear Camera Language">
**What it does well:**
- Following camera direction precisely
- Smooth dolly and tracking movements
- Static held shots
- Push-ins and pull-backs
- Pans and reveals

**Lean into this by:**
- Using standard camera terminology
- Being specific about movement timing
- Describing what the camera reveals
- Connecting camera movement to action

**Example maximizing this strength:**
"The camera starts in a close-up on her hands gripping the steering wheel, then slowly pulls back to reveal her tense face in the rearview mirror, continuing to pull back through the rear window to show the empty road behind her stretching into darkness."
</strength>

<strength name="Stylized Aesthetics">
**What it does well:**
- Painterly, artistic looks
- Noir high-contrast
- Analog film grain
- Fashion editorial style
- Animation styles (2D, 3D)
- Surreal and dreamlike

**Lean into this by:**
- Naming specific styles early in prompt
- Describing key visual characteristics
- Referencing known styles or films
- Committing fully to the aesthetic

**Example maximizing this strength:**
"A painterly impressionist scene of a woman reading by a window. Soft, dappled brushwork, Monet-inspired color palette of soft blues and greens. The light dissolves into pure color at the edges. Dreamy, ethereal atmosphere."
</strength>

<strength name="Lighting and Mood Control">
**What it does well:**
- Backlighting and silhouettes
- Specific color palettes
- Soft rim light
- Flickering and dynamic light (fire, neon)
- Dramatic contrast

**Lean into this by:**
- Specifying light sources
- Describing light quality (hard/soft)
- Including color temperature
- Using light for emotional effect

**Example maximizing this strength:**
"Warm candlelight flickers across her face, casting dancing shadows on the wall behind her. The soft, warm glow creates deep contrast against the darkness of the room. Rim light from an unseen window catches the edges of her hair."
</strength>

<strength name="Voice and Dialogue">
**What it does well:**
- Characters speaking naturally
- Various languages
- Singing
- Different voice styles and deliveries
- Synchronized lip movement

**Lean into this by:**
- Putting dialogue in quotation marks
- Describing delivery style
- Specifying accents when relevant
- Keeping dialogue concise

**Example maximizing this strength:**
"She leans in, whispering conspiratorially: 'They don't know we're here.' He responds with a nervous laugh, voice cracking: 'Are you sure about this?' The tension in their hushed voices fills the silence."
</strength>

</strengths>

<limitations>

<limitation name="Text and Logos" severity="hard">
**The problem:**
LTX-2 cannot reliably generate readable text, signs, brand names, or written content.

**Symptoms:**
- Garbled, illegible text
- Wrong letters or symbols
- Inconsistent text across frames

**Avoid:**
- Signs with specific text
- Book/newspaper content needing to be read
- Brand names or logos
- Written notes or letters as key props

**Workarounds:**
- Show someone reading without showing what they read
- Use environmental context instead of signs
- Show reaction to text rather than text itself
- Make text incidental blur in background

**Instead of:** "A neon sign reading 'BAR'"
**Try:** "Neon signs cast colorful reflections, their glow illuminating the wet street"
</limitation>

<limitation name="Complex Physics" severity="hard">
**The problem:**
Rapid, complex physical movements often result in artifacts, impossible poses, or glitches.

**Problematic movements:**
- Jumping/leaping
- Juggling multiple objects
- Rapid spinning
- Acrobatic flips
- Fast sports movements (swinging bat, throwing)
- Complex dance choreography

**Works better:**
- Walking, running at moderate pace
- Slow, deliberate gestures
- Dancing (simple, flowing movements)
- Turning, looking around
- Hand and facial movements
- Slow-motion action

**Instead of:** "He backflips off the building"
**Try:** "He stands at the edge, looks down, then steps back slowly, wind whipping his coat"
</limitation>

<limitation name="Scene Complexity" severity="moderate">
**The problem:**
Too many characters, objects, or simultaneous actions reduce clarity and increase errors.

**Problematic:**
- More than 2-3 characters in active focus
- Crowd scenes with individual detail
- Multiple simultaneous actions
- Cluttered, busy compositions

**Works better:**
- 1-2 main subjects
- Crowds as background blur
- Sequential actions (one thing, then another)
- Clean, focused compositions

**Instead of:** "A busy marketplace with dozens of people, each doing different activities"
**Try:** "A woman weaves through a crowded marketplace, the crowd a soft blur around her focused face"
</limitation>

<limitation name="Conflicting Lighting" severity="moderate">
**The problem:**
Mixing contradictory light sources without motivation causes visual confusion.

**Problematic:**
- "Warm sunset with cold fluorescent light"
- "Candlelit room with harsh daylight"
- Multiple colored lights from nowhere

**Works better:**
- Consistent, motivated lighting
- Single dominant light source
- Logical color temperature
- If mixing, explain the source (neon signs + streetlamps)

**Instead of:** "Warm golden hour light with blue moonlight"
**Try:** "Golden hour light streams through the window, while blue-ish evening light enters from the opposite side as dusk approaches"
</limitation>

<limitation name="Internal Emotional States" severity="moderate">
**The problem:**
LTX-2 can't visualize abstract internal states. "She feels anxious" gives no visual information.

**Instead of abstract emotions, show:**

| Abstract | Visual Equivalent |
|----------|-------------------|
| Feels sad | Tears well in her eyes, shoulders slump |
| Seems nervous | Wrings hands, eyes dart, shifts weight |
| Is angry | Jaw clenches, fists tighten, nostrils flare |
| Looks confused | Furrows brow, tilts head, uncertain stance |
| Feels happy | Smile spreads, eyes crinkle, posture opens |
| Seems scared | Wide eyes, shrinks back, trembling |
| Is tired | Heavy eyelids, slow movement, slumped posture |

**Instead of:** "She feels overwhelmed with grief"
**Try:** "Her face crumples, tears streaming down her cheeks as her body shakes with silent sobs"
</limitation>

<limitation name="Prompt Overcomplexity" severity="moderate">
**The problem:**
Adding too many instructions increases the chance some will be ignored or cause conflicts.

**Problematic:**
- 10+ specific requirements in one prompt
- Contradictory instructions
- Too many characters, actions, camera moves
- Kitchen-sink approach

**Works better:**
- 4-8 well-chosen sentences
- Clear priority (what matters most)
- One main action or moment
- Coherent, focused vision

**Rule of thumb:** If your prompt is longer than a paragraph, simplify it. Start simple, add complexity through iteration.
</limitation>

<limitation name="Exact Continuity" severity="moderate">
**The problem:**
Generating multiple shots with exact character/position continuity is inconsistent.

**Problematic:**
- Character in exact same pose across generations
- Perfect costume matching between shots
- Precise prop placement continuity

**Works better:**
- Use consistent description blocks
- Accept some variation between generations
- Focus on overall consistency (same character type, same location type)
- Use for mood/style consistency rather than exact matching
</limitation>

</limitations>

<decision_guide>

**Before writing your prompt, check:**

| Question | If Yes | If No |
|----------|--------|-------|
| Does it require readable text? | Rethink/remove | Proceed |
| Complex acrobatic movement? | Simplify action | Proceed |
| More than 3 characters in focus? | Reduce or blur extras | Proceed |
| Conflicting light sources? | Unify or motivate | Proceed |
| Internal emotions described? | Convert to visual | Proceed |
| Prompt over 10 sentences? | Simplify | Proceed |
| Need exact multi-shot continuity? | Adjust expectations | Proceed |

</decision_guide>

<quality_checklist>
Before finalizing your prompt:

- [ ] No required text or readable signs
- [ ] Physics are realistic (no acrobatics)
- [ ] 1-2 main subjects, not crowds
- [ ] Lighting is consistent/motivated
- [ ] Emotions shown through visual cues
- [ ] Prompt is focused, not overloaded
- [ ] Playing to LTX-2's strengths
</quality_checklist>

<summary>
**Maximize:**
- Cinematic framing and camera work
- Single-subject emotional moments
- Atmospheric conditions (fog, rain, golden hour)
- Stylized aesthetics
- Clear lighting with mood
- Voice and dialogue

**Minimize:**
- Text and readable signs
- Complex physical stunts
- Crowded scenes with many active subjects
- Conflicting/unmotivated lighting
- Abstract emotional descriptions
- Overly complex prompts
</summary>

</reference>
