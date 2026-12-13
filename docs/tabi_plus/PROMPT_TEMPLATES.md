# TABI+（旅の日本語）Layer 1.5 — Reusable Production Prompt Architecture (`PROMPT_TEMPLATES.md`)

> **Mandatory Gate (Rule #14)**: No image or video asset for TABI+ (L01–L08) may be generated via ad-hoc prompting. Every lesson must first instantiate a concrete Layer 1.5 spec (`docs/tabi_plus/Lxx_STORYBOARD_AND_PROMPTS.md`) derived strictly from `docs/tabi_plus/L1_SCRIPTS_L01_L08.md` and the reusable templates in this file.

## Global Visual Craft & Non-Negotiable Constraints

All templates (A–F) inherit these global standards across L01–L08:

1. **Single Master Keyframe (`KEYFRAME_CLEAN`)**: Every lesson generates **one** clean, textless, photorealistic master keyframe first. Both the 4 editorial slides (Templates B–E) and the live-action POV video Cut 1 (Template F) **must** reference `KEYFRAME_CLEAN`. Never pass a titled cover slide (`SLIDE_COVER`) or any image containing overlaid text/UI into video generation.
2. **Editorial Aesthetic**: Casa BRUTUS / Kinfolk magazine photography sensibility — natural Japanese daylight, understated architectural composition, authentic textures, 35mm cinema optics, warm neutral color grading. Zero flat 2D PowerPoint boxes, zero neon SaaS badges, zero AI-template clutter.
3. **Photoreal Real Japanese Humans**: All characters (airport/hotel/shop staff and recurring traveler) must be realistic, ordinary, natural-looking people in real Japanese environments — never anime, cartoon, or overly airbrushed illustrations.
4. **Recurring Traveler Continuity**: Late-20s solo traveler wearing a clean white T-shirt under an olive-green overshirt and carrying a compact charcoal-gray daypack.
5. **Aspect Ratio**: `16:9` widescreen across all slides and video clips.
6. **Exact Layer 1 Verbatim Text**: Any Japanese text rendered on Templates B, C, or D must match `docs/tabi_plus/L1_SCRIPTS_L01_L08.md` character-for-character.
7. **Zero Personal Names**: Never include personal names in prompts, visible badges, name tags, or on-screen text.
8. **Zero English Speech in Video**: Video prompts must enforce Japanese-only speech (or silent listening beats) with zero English audio and zero on-screen text/subtitles; final web/slide delivery strips video audio via `ffmpeg -an` and syncs native Japanese MP3 tracks.

---

## Asset Dependency Graph (Per Lesson)

```text
Layer 1 SSOT (L1_SCRIPTS_L01_L08.md)
        │
        ▼
Layer 1.5 Spec (Lxx_STORYBOARD_AND_PROMPTS.md)
        │
        ▼
[Template A] KEYFRAME_CLEAN (16:9, ZERO text / ZERO UI)
   ├──► [Template B] SLIDE_COVER      (image_references: [KEYFRAME_CLEAN])
   ├──► [Template C] SLIDE_PHRASES    (image_references: [KEYFRAME_CLEAN])
   ├──► [Template D] SLIDE_ROLEPLAY   (image_references: [KEYFRAME_CLEAN])
   ├──► [Template E] SLIDE_CHALLENGE  (image_references: [KEYFRAME_CLEAN])
   └──► [Template F-1] VIDEO_CUT_1    (image_references: [KEYFRAME_CLEAN], 0–10s)
              │
              ▼ (ffmpeg -sseof -0.1 last-frame extract / video_references)
        [Template F-2] VIDEO_CUT_2    (10–20s seamless extension)
```

---

## Template A: Clean Textless Master Keyframe (`KEYFRAME_CLEAN`)

- **Purpose**: The SINGLE canonical reference image for BOTH slides (B–E) AND video generation (F).
- **Aspect Ratio**: `16:9`
- **Image References**: None (first generation in the lesson pipeline).
- **Hard Constraints**:
  - **ZERO text, ZERO logos, ZERO typography, ZERO UI overlays, ZERO watermarks** anywhere in the frame.
  - Real-world background environmental signage (if present) must remain softly out of focus (shallow depth-of-field bokeh) with no added graphic overlays.
  - Reserve clean open negative space on one side of the frame (typically upper-left or upper-right) so downstream `SLIDE_COVER` and `SLIDE_CHALLENGE` can place restrained typography/cards without obscuring faces.

### Fixed Variable Slots
- `{{LOCATION}}`: Specific Japanese venue, architectural details, and background atmosphere.
- `{{CHARACTER_DESC}}`: Subject(s), age range, posture, expression, wardrobe, and gaze direction.
- `{{PROPS}}`: Authentic scene-specific real-world objects grounded in the lesson.
- `{{LIGHTING}}`: Time of day, direction, softness, and color temperature of natural Japanese daylight.
- `{{CAMERA_LENS}}`: Default — `35mm cinema lens, f/2.0 shallow depth of field, eye-level natural framing, natural Japanese daylight, subtle film grain`.

### Prompt Template (`KEYFRAME_CLEAN`)

```text
Editorial live-action photograph in the style of Casa BRUTUS and Kinfolk magazine, 16:9 widescreen composition.
Setting: {{LOCATION}}.
Subject: {{CHARACTER_DESC}}.
Props & environment details: {{PROPS}}.
Lighting & color: {{LIGHTING}}. Balanced, natural skin tones, muted architectural neutrals, authentic Japanese atmosphere.
Camera: {{CAMERA_LENS}}. Clean open negative space in the upper frame for balanced editorial composition.
Strict constraints: Photorealistic live-action photography only, real human appearance, no anime or illustration style. ZERO text, ZERO logos, ZERO typography, ZERO UI overlays, ZERO watermarks, ZERO readable name tags anywhere in the image. Keep any distant environmental signage softly blurred in natural bokeh.
```

---

## Template B: Editorial Cover Slide (`SLIDE_COVER`)

- **Purpose**: Lesson opening cover slide with restrained magazine-grade typography layered cleanly over `KEYFRAME_CLEAN`.
- **Aspect Ratio**: `16:9`
- **Image References**: `[KEYFRAME_CLEAN]` (mandatory).
- **Hard Constraints**:
  - Preserve the exact subject, wardrobe, lighting, and location of `KEYFRAME_CLEAN`.
  - Add **only** the three specified typography elements in the open negative space.
  - Zero extra icons, zero progress badges, zero drop-shadow boxes, zero decorative borders.

### Fixed Variable Slots
- `{{NN}}`: Two-digit lesson number (e.g., `01`–`08`).
- `{{TITLE_JA}}`: Exact Japanese lesson title from Layer 1.
- `{{TITLE_EN}}`: Concise English subtitle.
- `{{NEGATIVE_SPACE_PLACEMENT}}`: e.g., `upper-left open negative space` or `upper-right open negative space`.

### Prompt Template (`SLIDE_COVER`)

```text
Using the referenced KEYFRAME_CLEAN photograph as the exact base image, preserve the subject, lighting, wardrobe, and background unchanged, and add restrained Casa BRUTUS / Kinfolk editorial typography cleanly placed in the {{NEGATIVE_SPACE_PLACEMENT}} (never overlapping faces):
- Small uppercase tracking eyebrow: "TABI+ | LESSON {{NN}}"
- Clean modern Japanese sans-serif headline: "{{TITLE_JA}}"
- Subtle understated English subtitle directly below: "{{TITLE_EN}}"
Use crisp high-contrast minimal typography with subtle natural readability over the background (no opaque boxes, no drop-shadow stickers, no badges, no extra icons, no additional text anywhere else in the frame). Render all Japanese characters accurately verbatim.
```

---

## Template C: 3-Vignette Survival Phrases (`SLIDE_PHRASES`)

- **Purpose**: Visual memory anchor for the lesson's 3 core survival phrases from Layer 1.
- **Aspect Ratio**: `16:9`
- **Image References**: `[KEYFRAME_CLEAN]` (mandatory for location, lighting, and character continuity).
- **Hard Constraints**:
  - 3 equal-width vertical photographic vignettes arranged side-by-side with thin, clean white/off-white editorial gutters.
  - Each vignette carries **one** clean frosted translucent pill at the lower third containing the exact Layer 1 Japanese phrase.
  - No cartoon icons, no cluttered grammar boxes, no extra explanatory paragraphs.

### Fixed Variable Slots
- `{{VIGNETTE_1_SCENE}}`, `{{VIGNETTE_2_SCENE}}`, `{{VIGNETTE_3_SCENE}}`: Concrete real-world micro-moments matching the lesson setting and `KEYFRAME_CLEAN` continuity.
- `{{PHRASE_1}}`, `{{PHRASE_2}}`, `{{PHRASE_3}}`: Exact verbatim Japanese survival phrases from Layer 1.
- `{{SUB_1}}`, `{{SUB_2}}`, `{{SUB_3}}`: Compact English glosses placed subtly beneath each Japanese phrase inside the same translucent pill.

### Prompt Template (`SLIDE_PHRASES`)

```text
Create a 16:9 editorial 3-panel vertical triptych photograph maintaining exact location, natural Japanese daylight, color palette, and character/wardrobe continuity from the referenced KEYFRAME_CLEAN image. Separate the 3 side-by-side photographic vignettes with thin, crisp off-white gutters:
- Left vignette: {{VIGNETTE_1_SCENE}}. Near the bottom, place a minimal frosted-glass translucent pill with crisp dark text: "{{PHRASE_1}}" and subtle smaller English underneath: "{{SUB_1}}".
- Center vignette: {{VIGNETTE_2_SCENE}}. Near the bottom, place a matching frosted-glass translucent pill with: "{{PHRASE_2}}" and subtle smaller English underneath: "{{SUB_2}}".
- Right vignette: {{VIGNETTE_3_SCENE}}. Near the bottom, place a matching frosted-glass translucent pill with: "{{PHRASE_3}}" and subtle smaller English underneath: "{{SUB_3}}".
Casa BRUTUS / Kinfolk editorial photography aesthetic, 35mm cinema look, photorealistic real humans. Render every Japanese character verbatim with zero typos, zero extra titles, zero badges, and zero decorative clutter.
```

---

## Template D: 4-Panel Cinematic Roleplay (`SLIDE_ROLEPLAY`)

- **Purpose**: 2x2 cinematic film-still sequence illustrating the complete Layer 1 realistic dialogue.
- **Aspect Ratio**: `16:9`
- **Image References**: `[KEYFRAME_CLEAN]` (mandatory for exact actor, uniform, traveler wardrobe, and venue lock).
- **Hard Constraints**:
  - 2x2 grid of 4 widescreen cinema film stills separated by thin, crisp off-white gutters.
  - Left-to-right, top-to-bottom progression (Panel 1 → Panel 2 → Panel 3 → Panel 4).
  - Clean, understated translucent/white editorial dialogue bubbles positioned away from faces, displaying **exact Layer 1 Japanese dialogue** verbatim.
  - Photorealistic film stills only — never manga or comic-book drawing style.

### Fixed Variable Slots
- `{{PANEL_1_SCENE}}` … `{{PANEL_4_SCENE}}`: Camera angle, blocking, gesture, and expression for each beat.
- `{{PANEL_1_DIALOGUE}}` … `{{PANEL_4_DIALOGUE}}`: Exact verbatim Japanese lines from Layer 1 `2. リアル会話`.

### Prompt Template (`SLIDE_ROLEPLAY`)

```text
Create a 16:9 2x2 grid of 4 cinematic live-action film stills separated by thin, crisp off-white gutters, preserving the exact location, lighting, staff uniform, and traveler wardrobe from the referenced KEYFRAME_CLEAN photograph. Reading left-to-right, top-to-bottom:
- Panel 1 (Top-Left): {{PANEL_1_SCENE}}. Clean minimal editorial speech bubble away from faces: "{{PANEL_1_DIALOGUE}}".
- Panel 2 (Top-Right): {{PANEL_2_SCENE}}. Clean minimal editorial speech bubble away from faces: "{{PANEL_2_DIALOGUE}}".
- Panel 3 (Bottom-Left): {{PANEL_3_SCENE}}. Clean minimal editorial speech bubble away from faces: "{{PANEL_3_DIALOGUE}}".
- Panel 4 (Bottom-Right): {{PANEL_4_SCENE}}. Clean minimal editorial speech bubble away from faces: "{{PANEL_4_DIALOGUE}}".
35mm cinema lens, natural Japanese daylight, photorealistic live-action photography (never anime or comic art). Keep speech bubbles understated, sharp, and legible with every Japanese character rendered verbatim and zero extra headers or badges.
```

---

## Template E: POV Speaking Challenge (`SLIDE_CHALLENGE`)

- **Purpose**: Live speaking-practice prompt slide putting the learner directly in first-person eye contact with the Japanese staff/interlocutor.
- **Aspect Ratio**: `16:9`
- **Image References**: `[KEYFRAME_CLEAN]` (mandatory).
- **Hard Constraints**:
  - Direct first-person POV framing: the Japanese staff member looks warmly straight into the camera lens as if waiting for the learner to speak.
  - Restrained frosted-glass `MISSION` icon card placed in the open negative space (never overlapping the staff's face).
  - **Visual cues ONLY** on the card (minimalist line icons + short 1–2 word target cue / arrow / `?`) — **NEVER print the full Japanese model answer sentence** on the slide.

### Fixed Variable Slots
- `{{POV_SUBJECT}}`: Exact eye-level POV framing of the Japanese staff member matching `KEYFRAME_CLEAN`.
- `{{MISSION_LABEL}}`: Short uppercase label (e.g., `MISSION 01`).
- `{{MISSION_VISUAL_CUES}}`: Minimalist monochrome line icons and visual cue layout (e.g., bus icon + location pin + `?`).
- `{{CARD_PLACEMENT}}`: Open negative-space corner (e.g., `upper-left` or `upper-right`).

### Prompt Template (`SLIDE_CHALLENGE`)

```text
Using the referenced KEYFRAME_CLEAN photograph for exact location, natural Japanese daylight, and staff uniform continuity, create a 16:9 first-person POV live-action photograph:
Subject & framing: {{POV_SUBJECT}}, looking warmly and directly into the camera lens with an attentive, welcoming expression as if waiting for the viewer to speak. 35mm cinema lens, eye-level POV, shallow depth of field.
Overlay card: In the {{CARD_PLACEMENT}} open negative space (completely clear of the person's face), place a single compact, understated frosted-glass translucent card with a thin 1px white border:
- Tiny uppercase header: "{{MISSION_LABEL}}"
- Visual cues ONLY: {{MISSION_VISUAL_CUES}}
Strict constraints: Photorealistic live-action photography. Do NOT write any full Japanese sentence, romaji, or answer text on the card or anywhere in the image. Zero extra badges, zero timers, zero cluttered graphics.
```

---

## Template F: Live-Action POV Video — Cut 1 (0–10s) & Cut 2 (10–20s Last-Frame Extension)

- **Purpose**: Seamless 20-second photorealistic first-person POV speaking challenge video composed of two linked 10-second clips (Rule #2, Rule #3, Rule #4, Rule #14).
- **Hard Constraints**:
  1. **Cut 1 MUST start from `KEYFRAME_CLEAN`** (`image_references: [KEYFRAME_CLEAN]`). **NEVER** start from `SLIDE_COVER` or any image with text/UI.
  2. **Cut 2 MUST continue directly from Cut 1's last frame** (extracted via `ffmpeg -sseof -0.1 -i cut1.mp4 -frames:v 1 cut1_lastframe.png` or via `video_references: [cut1.mp4]`), locking identical actor, uniform, lighting, camera position, and background.
  3. **Real Japanese human** (photoreal live-action only).
  4. **ZERO English speech** — Japanese speech only during speaking beats, and natural silence during the student's listening window.
  5. **ZERO on-screen text**, zero subtitles, zero watermarks, zero UI overlays.
  6. **Explicit second-by-second blocking** required in both cuts.
  7. **Audio Post-Processing (Rule #3)**: Always strip video audio (`ffmpeg -an`) before web/slide integration and sync native Japanese MP3 tracks (generated via Chrome AI Studio / TTS) to guarantee 0% risk of foreign-language artifacts.

### Fixed Variable Slots — Cut 1 (0–10s)
- `{{LOCATION_LIGHTING}}`: Venue and natural lighting matching `KEYFRAME_CLEAN`.
- `{{ACTOR_CONTINUITY}}`: Exact actor and wardrobe continuity from `KEYFRAME_CLEAN`.
- `{{CUT1_0_3S_ACTION}}`: Opening greeting / visual cue (`0–3s`).
- `{{CUT1_3_8S_ACTION}}`: Silent listening beat for the learner's 5-second response (`3–8s`).
- `{{CUT1_8_10S_ACTION}}`: Recognition nod and physical gesture/transition pose held cleanly at `10s` (`8–10s`).

### Prompt Template (`VIDEO_CUT_1` — 0–10s)

```text
First-person POV live-action video continuing directly from the referenced KEYFRAME_CLEAN frame, 16:9 widescreen, 35mm cinema camera locked at eye level with subtle natural handheld micro-movement.
Setting & lighting: {{LOCATION_LIGHTING}}.
Subject: {{ACTOR_CONTINUITY}} — a real Japanese person, photorealistic live-action footage.
Second-by-second blocking:
- 0–3s: {{CUT1_0_3S_ACTION}}
- 3–8s: {{CUT1_3_8S_ACTION}} (silent listening beat: actor remains silent, holding warm, attentive eye contact with natural blinking and a gentle encouraging nod while waiting for the viewer to speak).
- 8–10s: {{CUT1_8_10S_ACTION}} (hold the clean transition gesture steadily through second 10 for seamless continuation).
Strict constraints: Real Japanese human, photorealistic live-action only. Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

### Fixed Variable Slots — Cut 2 (10–20s Last-Frame Extension)
- `{{CUT2_10_13S_ACTION}}`: Immediate seamless continuation from Cut 1's ending gesture (`10–13s`).
- `{{CUT2_13_18S_ACTION}}`: Secondary prop interaction / follow-up listening beat (`13–18s`).
- `{{CUT2_18_20S_ACTION}}`: Warm reassuring nod / polite closing beat (`18–20s`).

### Prompt Template (`VIDEO_CUT_2` — 10–20s Last-Frame Extension)

```text
Seamless direct continuation from the exact final frame of Cut 1 (identical real Japanese actor, uniform, lighting, camera angle, depth of field, and background — zero jump cut, zero wardrobe or lighting shift), 16:9 widescreen, 35mm cinema eye-level POV.
Second-by-second blocking:
- 0–3s (timeline 10–13s): {{CUT2_10_13S_ACTION}}
- 3–8s (timeline 13–18s): {{CUT2_13_18S_ACTION}}
- 8–10s (timeline 18–20s): {{CUT2_18_20S_ACTION}}
Strict constraints: Maintain 100% visual continuity with Cut 1's last frame. Real Japanese human, photorealistic live-action only. Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```
