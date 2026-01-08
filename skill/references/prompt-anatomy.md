<reference>
<name>LTX-2 Prompt Anatomy</name>

<overview>
Every effective LTX-2 prompt contains six essential elements that work together to produce high-quality video output. Missing elements lead to unpredictable results; strong elements give the model clear direction.
</overview>

<the_six_elements>

<element number="1" name="Shot Establishment">
<purpose>
Tell the model what kind of camera framing and film style to use. This sets the visual language for the entire generation.
</purpose>

<components>
- **Shot scale:** How much of the subject/scene is visible
- **Film genre:** The cinematic tradition to draw from
- **Category:** Live action, animation, stylized
</components>

<examples>
- "A cinematic wide shot..."
- "An intimate close-up..."
- "A documentary-style handheld medium shot..."
- "A stylized 2D animated establishing shot..."
- "A noir-inspired low-angle shot..."
</examples>

<placement>
Always FIRST in the prompt. Opens with "A/An [adjective] [shot type]..."
</placement>
</element>

<element number="2" name="Scene Setting">
<purpose>
Establish the physical environment, lighting conditions, and atmospheric qualities that ground the scene in a specific place and mood.
</purpose>

<components>
- **Location:** Where the scene takes place
- **Lighting:** Source, quality, color temperature
- **Atmosphere:** Weather, particles, environmental effects
- **Color palette:** Overall tonal direction
- **Textures:** Surface qualities visible in scene
</components>

<examples>
- "...in a rain-slicked Tokyo alley, neon signs reflecting in puddles, steam rising from grates..."
- "...inside a sun-drenched Tuscan kitchen, warm light streaming through dusty windows..."
- "...on a fog-shrouded mountain peak at dawn, cold blue light breaking through clouds..."
- "...within a cramped submarine interior, harsh red emergency lighting casting deep shadows..."
</examples>

<placement>
Immediately after shot establishment, integrated naturally into the sentence flow.
</placement>
</element>

<element number="3" name="Action Description">
<purpose>
Describe what happens in the scene as a flowing sequence with clear beginning, middle, and end. This gives the video temporal structure.
</purpose>

<components>
- **Starting state:** Where things begin
- **Key action:** The main event or movement
- **Progression:** How things develop
- **Resolution:** Where things end up
</components>

<rules>
- ALWAYS use present tense ("walks" not "walked")
- Write as continuous flow, not bullet points
- Keep physics realistic (avoid complex acrobatics)
- One main action per prompt, with natural micro-movements
</rules>

<examples>
**Good - Clear temporal flow:**
"He stands motionless at first, then slowly raises his hand to shield his eyes from the light. His fingers spread, catching the rays between them. He squints, then a smile slowly spreads across his face."

**Bad - Static, no progression:**
"A man standing with his hand up, blocking light."

**Bad - Past tense:**
"He stood there and raised his hand, then he smiled."

**Bad - Too complex:**
"He backflips, catches a sword mid-air, spins and throws it at the target while dodging arrows."
</examples>

<placement>
Core of the prompt, following scene setting. Takes up most of the prompt's middle section.
</placement>
</element>

<element number="4" name="Character Definition">
<purpose>
Provide enough physical detail for the model to render consistent, believable characters. Express emotions through visible cues, not internal states.
</purpose>

<components>
- **Demographics:** Age, gender (if relevant)
- **Physical features:** Hair, build, distinguishing characteristics
- **Clothing:** What they're wearing, condition of clothes
- **Emotional state:** Expressed through VISIBLE cues only
</components>

<emotion_translation>
| Internal State | Visual Expression |
|----------------|-------------------|
| Nervous | Wringing hands, darting eyes, shifting weight |
| Sad | Downcast eyes, slumped shoulders, tears |
| Angry | Clenched jaw, narrowed eyes, tight fists |
| Happy | Wide smile, bright eyes, relaxed posture |
| Scared | Wide eyes, backing away, trembling |
| Tired | Dark circles, heavy eyelids, slow movements |
| Confused | Furrowed brow, tilted head, uncertain stance |
| Determined | Set jaw, focused gaze, forward lean |

**NEVER write:** "She feels sad" / "He seems nervous" / "She is happy"
**ALWAYS write:** "Tears well in her eyes" / "His hands tremble" / "A smile lights up her face"
</emotion_translation>

<detail_scaling>
- **Close-up:** High detail (wrinkles, eye color, fabric texture)
- **Medium shot:** Moderate detail (clothing style, hair, posture)
- **Wide shot:** Lower detail (silhouette, color blocks, general type)

Match your description detail to your shot scale.
</detail_scaling>

<examples>
**Close-up appropriate:**
"A woman in her 60s with silver-streaked hair pulled back in a loose bun, deep laugh lines around her warm brown eyes, wearing a paint-stained linen shirt. A tear traces down her weathered cheek as her lips press together, fighting emotion."

**Wide shot appropriate:**
"A lone figure in a red coat stands against the snow, shoulders hunched against the wind."
</examples>

<placement>
Woven into the prompt, typically introduced early when the subject first appears.
</placement>
</element>

<element number="5" name="Camera Movement">
<purpose>
Direct how the virtual camera behaves during the shot. This adds dynamism and guides viewer attention.
</purpose>

<components>
- **Movement type:** How the camera moves through space
- **Timing:** When movements occur
- **Relationship to subject:** How camera relates to what's happening
- **End position:** Where the camera settles
</components>

<movement_vocabulary>
| Term | Meaning | Effect |
|------|---------|--------|
| Push in / Dolly in | Camera moves toward subject | Builds intimacy, tension |
| Pull back / Dolly out | Camera moves away from subject | Reveals context, distance |
| Track / Follow | Camera moves alongside subject | Movement, journey |
| Pan | Camera rotates horizontally | Surveys space, reveals |
| Tilt | Camera rotates vertically | Scale, height reveal |
| Crane up/down | Camera rises or descends | Power, perspective shift |
| Static | Camera doesn't move | Contemplation, stability |
| Handheld | Slight natural movement | Urgency, documentary feel |
| Orbit / Circle | Camera moves around subject | Emphasis, examination |
</movement_vocabulary>

<examples>
"The camera slowly pushes in as she speaks, closing the distance until her face fills the frame."

"Starting wide, the camera tracks alongside him as he walks, then cranes up to reveal the city sprawling beyond."

"The camera remains static, holding on the empty doorway as footsteps echo in the distance."

"Handheld camera follows close behind as she runs through the corridor, sharing her urgency."
</examples>

<placement>
Integrated into action description, indicating when camera moves in relation to the action.
</placement>
</element>

<element number="6" name="Audio Description">
<purpose>
Define the soundscape of the scene including ambient sounds, music, and dialogue. LTX-2 can generate videos with audio, so this element matters.
</purpose>

<components>
- **Ambient sound:** Environmental audio
- **Sound effects:** Specific sounds from actions
- **Music/Score:** Background musical atmosphere
- **Dialogue:** Spoken words with delivery style
</components>

<dialogue_format>
- Place spoken words in "quotation marks"
- Include delivery style (whispered, shouted, calmly)
- Specify accent or voice quality if important
- Indicate language if not English

**Format:** Character says [delivery]: "Dialogue"

**Examples:**
- He whispers urgently: "We need to go. Now."
- She says with a Southern drawl: "Well, isn't that just something."
- The robot intones in a flat monotone: "Processing complete."
- He shouts over the wind: "Can you hear me?"
</dialogue_format>

<ambient_examples>
- "The hum of fluorescent lights fills the silence"
- "Distant thunder rumbles as rain patters against glass"
- "A clock ticks steadily in the quiet room"
- "City traffic drones far below"
- "Wind howls through the empty streets"
- "The crackle of a fireplace provides warmth"
</ambient_examples>

<music_examples>
- "Tense strings build slowly in the background"
- "A melancholic piano melody plays softly"
- "Electronic bass pulses with the neon lights"
- "Triumphant orchestral score swells"
- "Soft jazz drifts from a nearby bar"
</music_examples>

<placement>
Near the end of the prompt, after action description. Dialogue integrates into action when spoken.
</placement>
</element>

</the_six_elements>

<prompt_structure_template>

```
[SHOT ESTABLISHMENT - Shot type + style] of [CHARACTER DEFINITION - who with physical details] [SCENE SETTING - where + lighting + atmosphere]. [ACTION DESCRIPTION - what happens, present tense, beginning to end]. [CAMERA MOVEMENT - how camera behaves during action]. [CHARACTER continues ACTION, showing EMOTION through VISUAL CUES]. [DIALOGUE if any - "Words" with delivery style]. [AUDIO - ambient sounds, music]. [STYLE MARKER - aesthetic summary].
```

**Example applying template:**

```
A cinematic medium shot of a jazz musician in his 50s with graying temples and a well-worn suit, sitting alone on a dimly lit stage, a single spotlight casting long shadows behind him. He lifts his saxophone slowly, closes his eyes, and begins to play. The camera pushes in gently as the first notes fill the empty club, catching the glint of tears on his cheeks. His fingers move with practiced grace across the keys as the melody grows more intense, then softens to a whisper. The last note hangs in the air as he lowers the instrument, exhaling slowly. The ambient hum of the old building settles around him, mixing with the fading reverb of his song. Intimate jazz club aesthetic with warm amber tones and rich shadows.
```

</prompt_structure_template>

<common_mistakes>

<mistake name="Missing shot establishment">
**Bad:** "A woman walks through a garden"
**Good:** "A cinematic tracking shot of a woman walking through a garden"
</mistake>

<mistake name="Internal emotions">
**Bad:** "He feels overwhelmed by grief"
**Good:** "His shoulders shake with silent sobs, face buried in his hands"
</mistake>

<mistake name="Past tense">
**Bad:** "She walked to the window and looked outside"
**Good:** "She walks to the window and looks outside"
</mistake>

<mistake name="No action progression">
**Bad:** "A man standing in the rain"
**Good:** "A man stands motionless in the rain, water streaming down his face. He slowly lifts his head toward the sky, letting the drops hit his closed eyes. A small smile forms as he spreads his arms wide."
</mistake>

<mistake name="Missing style marker">
**Bad:** [Prompt ends with action]
**Good:** "...Film noir aesthetic with high contrast shadows and desaturated colors."
</mistake>

<mistake name="No audio layer">
**Bad:** [No mention of sound]
**Good:** "Rain hammers the pavement as distant thunder rolls across the city."
</mistake>

</common_mistakes>

</reference>
