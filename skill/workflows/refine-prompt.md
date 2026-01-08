<workflow>
<name>Refine Existing LTX-2 Prompt</name>

<objective>
Analyze an existing LTX-2 prompt, identify weaknesses or missing elements, and improve it to produce better video generation results. This workflow diagnoses problems and applies targeted fixes.
</objective>

<required_reading>
**Load these references for analysis:**
1. `references/prompt-anatomy.md` - To check for missing elements
2. `references/strengths-limitations.md` - To identify constraint violations
3. `references/cinematography.md` - To improve camera/shot descriptions
</required_reading>

<process>

<step number="1" name="Receive the Prompt">
**Ask user to paste their existing prompt:**

"Paste your current LTX-2 prompt and I'll analyze it for improvements.

Also tell me: **What's not working?**
- Not getting the results you expected?
- Specific element not appearing?
- Wrong mood or style?
- Something else?"

**Capture:** Original prompt + user's pain points
</step>

<step number="2" name="Diagnostic Analysis">
**Check the prompt against the 6 Essential Elements:**

| Element | Present? | Quality |
|---------|----------|---------|
| Shot Establishment | Yes/No/Partial | Strong/Weak/Missing |
| Scene Setting | Yes/No/Partial | Strong/Weak/Missing |
| Action Description | Yes/No/Partial | Strong/Weak/Missing |
| Character Definition | Yes/No/Partial | Strong/Weak/Missing |
| Camera Movement | Yes/No/Partial | Strong/Weak/Missing |
| Audio Description | Yes/No/Partial | Strong/Weak/Missing |

**Check for Common Problems:**

<problem name="vague_emotions">
**Symptom:** "She feels sad" or "He looks happy"
**Fix:** Replace with visual cues - "tears stream down her face" or "a wide grin spreads across his face"
</problem>

<problem name="no_camera_direction">
**Symptom:** No mention of how the camera behaves
**Fix:** Add camera movement and framing - "the camera slowly pushes in" or "static wide shot"
</problem>

<problem name="no_action_flow">
**Symptom:** Static description, no beginning/middle/end
**Fix:** Add temporal progression - what happens first, then what, then how it ends
</problem>

<problem name="missing_atmosphere">
**Symptom:** No lighting, weather, or mood description
**Fix:** Add specific lighting and atmospheric details
</problem>

<problem name="overcomplicated">
**Symptom:** Too many characters, actions, or scene changes
**Fix:** Simplify to one clear focus, 1-2 subjects, single location
</problem>

<problem name="text_or_logos">
**Symptom:** Requires readable text, signs, or brand names
**Fix:** Remove or replace with visual alternatives
</problem>

<problem name="impossible_physics">
**Symptom:** Jumping, juggling, rapid complex movement
**Fix:** Simplify motion or choose actions LTX-2 handles well (walking, turning, gestures)
</problem>

<problem name="past_tense">
**Symptom:** "He walked" instead of "He walks"
**Fix:** Convert all verbs to present tense
</problem>

<problem name="no_style_marker">
**Symptom:** Prompt ends without aesthetic direction
**Fix:** Add style marker at the end (e.g., "cinematic noir aesthetic with high contrast shadows")
</problem>

<problem name="fragmented_format">
**Symptom:** Multiple paragraphs, bullet points, or broken structure
**Fix:** Consolidate into single flowing paragraph
</problem>
</step>

<step number="3" name="Report Findings">
**Present diagnosis to user:**

"**Prompt Analysis:**

**Strengths:**
- [What's working well]

**Issues Found:**
1. [Issue 1] - [Brief explanation]
2. [Issue 2] - [Brief explanation]
3. [Issue 3] - [Brief explanation]

**Recommended Fixes:**
- [Specific change 1]
- [Specific change 2]
- [Specific change 3]

Would you like me to apply these fixes and show you the improved prompt?"
</step>

<step number="4" name="Apply Fixes">
**Rewrite the prompt addressing all identified issues:**

1. Add missing elements
2. Strengthen weak descriptions
3. Fix technical problems (tense, format, constraints)
4. Enhance with appropriate cinematography and atmosphere
5. Ensure proper flow and style marker

**Show before/after comparison if helpful.**
</step>

<step number="5" name="Deliver Improved Prompt">
**Output format:**

**Original:**
```
[User's original prompt]
```

**Improved:**
```
[Refined prompt with all fixes applied]
```

**Changes Made:**
- [Change 1]
- [Change 2]
- [Change 3]

**Tips for this scene:**
- [Any scene-specific advice]
</step>

</process>

<quick_fixes_reference>

**Instant Improvements (apply these first):**

| Problem | Quick Fix |
|---------|-----------|
| No camera movement | Add "The camera [slowly pushes in / tracks / pans / remains static]" |
| Vague lighting | Add specific source: "warm golden sunlight" / "harsh fluorescent glow" / "flickering candlelight" |
| No atmosphere | Add: "fog drifts through the scene" / "dust particles float in the light" / "rain streaks the window" |
| Static subject | Add micro-movements: "she shifts her weight" / "his fingers tap nervously" / "wind stirs her hair" |
| No ending | Add resolution: "the camera holds on [final image]" / "she turns and walks away" |
| Missing style | Add at end: "[genre] aesthetic with [key visual characteristic]" |

**Tense Conversion Examples:**
- "walked" → "walks"
- "was standing" → "stands"
- "had been looking" → "looks"
- "turned around" → "turns around"

**Emotion → Visual Cue Conversions:**
- "felt nervous" → "wrings her hands, eyes darting"
- "was angry" → "jaw clenches, fists tighten"
- "seemed happy" → "breaks into a wide smile, eyes crinkling"
- "looked tired" → "dark circles under eyes, shoulders slumped"
- "felt scared" → "breath quickens, pupils dilate, backing away slowly"

</quick_fixes_reference>

<success_criteria>
Prompt refinement is complete when:
- [ ] All 6 essential elements are present and strong
- [ ] No LTX-2 constraint violations remain
- [ ] All verbs in present tense
- [ ] Single flowing paragraph format
- [ ] Style marker present at end
- [ ] User's original intent preserved while quality improved
</success_criteria>

<anti_patterns>
**Avoid:**
- Completely rewriting the prompt - preserve user's creative intent
- Adding complexity when simplification was needed
- Changing the core scene or mood without asking
- Ignoring the user's stated problem in favor of other issues
- Making the prompt longer without making it better
</anti_patterns>

</workflow>
