# TABI+（旅の日本語）Layer 1.5 — Reusable Production Prompt Architecture (`PROMPT_TEMPLATES.md`)

> **Mandatory Gates (Rule #14, Rule #15 & Rule #16)**:
> - **Rule #14**: No image or video asset for TABI+ (L01–L08) may be generated via ad-hoc prompting. Every lesson must first instantiate a concrete Layer 1.5 spec (`docs/tabi_plus/Lxx_STORYBOARD_AND_PROMPTS.md`) derived strictly from `docs/tabi_plus/L1_SCRIPTS_L01_L08.md` and the reusable templates in this file.
> - **Rule #15**: Every static slide (Slides 1–4: Templates B, C, D, E) **must** be generated in **two paired editions** from the exact same `KEYFRAME_CLEAN`:
>   - **Variant R (Romaji Edition — ABC Primary)**: Large, clear **Romaji** as the primary reading line + **small hiragana** directly below (for zero-beginner travelers who have not learned kana yet).
>   - **Variant J (Kana/Kanji Edition)**: Clean **Japanese Kana/Kanji** as the primary reading line (for learners practicing Japanese script).
>   - Web deliverables (Layer 4) must always provide a 1-tap **`ABC / かな / 漢字`** script toggle.
> - **Rule #16**: In `KEYFRAME_CLEAN`, `SLIDE_CHALLENGE`, and all live-action POV videos (`VIDEO_CUT_1` / `VIDEO_CUT_2`), the Japanese interlocutor **must maintain unbroken direct eye contact straight into the camera lens** for the entire shot (during greeting, during the 3–8s silent listening beat, and during the nod/response) — never looking sideways, away from the camera, or at other staff. In addition, wide-composition `KEYFRAME_CLEAN` is reserved for cover slides; POV videos and challenge reference cuts **must be framed tight at chest-up bust-up distance (`medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level`)** — never let the speaker talk from a distant wide shot. Finally, **never render an empty ghost-town venue** — every airport, hotel, konbini, cafe, restaurant, and station scene must include **authentic lived-in background life** (softly blurred passersby, other guests/shoppers, travelers rolling suitcases, or subtle staff movement in shallow depth-of-field bokeh).

## Global Visual Craft & Non-Negotiable Constraints

All templates (A–F) inherit these global standards across L01–L08:

1. **Single Master Keyframe (`KEYFRAME_CLEAN`)**: Every lesson generates **one** clean, textless, photorealistic master keyframe first. Both editions (Variant R & Variant J) of all 4 editorial slides (Templates B–E) and the live-action POV video Cut 1 (Template F) **must** reference `KEYFRAME_CLEAN`. Never pass a titled cover slide (`SLIDE_COVER`) or any image containing overlaid text/UI into video generation.
2. **True Zero-Beginner A1 Discipline (Rule #15)**: For L01–L04, every rendered phrase must be an ultra-short 3–5 word A1 utterance with zero verb conjugations (no te-form, no `〜たいんですが`, no `〜てもいいですか`).
3. **Dual-Edition Slide Parity (Variant R + Variant J)**: Always generate **Variant R (Romaji primary + small hiragana)** and **Variant J (Kana/Kanji)** as a matched pair referencing the identical `KEYFRAME_CLEAN`, preserving identical visual composition, lighting, and character continuity.
4. **Editorial Aesthetic**: Casa BRUTUS / Kinfolk magazine photography sensibility — natural Japanese daylight, understated architectural composition, authentic textures, 35mm cinema optics, warm neutral color grading. Zero flat 2D PowerPoint boxes, zero neon SaaS badges, zero AI-template clutter.
5. **Photoreal Real Japanese Humans**: All characters (airport/hotel/shop staff and recurring traveler) must be realistic, ordinary, natural-looking people in real Japanese environments — never anime, cartoon, or overly airbrushed illustrations.
6. **Recurring Traveler Continuity**: Late-20s solo traveler wearing a clean white T-shirt under an olive-green overshirt and carrying a compact charcoal-gray daypack.
7. **Aspect Ratio**: `16:9` widescreen across all slides and video clips.
8. **Exact Layer 1 Verbatim Text**: Any Romaji or Japanese text rendered on Templates B, C, D, or E must match `docs/tabi_plus/L1_SCRIPTS_L01_L08.md` character-for-character.
9. **Zero Personal Names**: Never include personal names in prompts, visible badges, name tags, or on-screen text.
10. **Zero English Speech in Video**: Video prompts must enforce Japanese-only speech (or silent listening beats) with zero English audio and zero on-screen text/subtitles; final web/slide delivery strips video audio via `ffmpeg -an` and syncs native Japanese MP3 tracks.
11. **Unbroken Direct Camera Eye Contact, 1m Conversational Distance & Lived-In Background Life (Rule #16)**: In `KEYFRAME_CLEAN` and all POV videos (`VIDEO_CUT_1` / `VIDEO_CUT_2`), the Japanese interlocutor must maintain **unbroken direct eye contact straight into the camera lens** throughout the entire shot (speaking beats, silent listening windows, and gestures/nods) — sideways glances, looking off-camera, or looking at other staff are strictly prohibited. Reserve wide `KEYFRAME_CLEAN` framing for cover slides; POV videos and challenge cuts must frame the speaker in a tight **chest-up bust-up (`medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level`)**, never a distant wide shot. Never render empty ghost-town spaces: always populate the softly blurred shallow-DOF background with authentic lived-in Japanese life (natural passersby, other customers, travelers rolling suitcases, or subtle distant staff movement).

---

## Asset Dependency Graph (Per Lesson)

```text
Layer 1 SSOT (L1_SCRIPTS_L01_L08.md — True A1)
        │
        ▼
Layer 1.5 Spec (Lxx_STORYBOARD_AND_PROMPTS.md)
        │
        ▼
[Template A] KEYFRAME_CLEAN (16:9, ZERO text / ZERO UI)
   ├──► [Template B] SLIDE_COVER      ─► Variant R (Romaji+hiragana) & Variant J (Kana/Kanji)
   ├──► [Template C] SLIDE_PHRASES    ─► Variant R (Romaji+hiragana) & Variant J (Kana/Kanji)
   ├──► [Template D] SLIDE_ROLEPLAY   ─► Variant R (Romaji+hiragana) & Variant J (Kana/Kanji)
   ├──► [Template E] SLIDE_CHALLENGE  ─► Variant R (ABC cue)         & Variant J (Kana/Kanji cue)
   └──► [Template F-1] VIDEO_CUT_1    (image_references: [KEYFRAME_CLEAN], 0–10s)
              │
              ▼ (ffmpeg -sseof -0.1 last-frame extract / video_references)
        [Template F-2] VIDEO_CUT_2    (10–20s seamless extension)
```

---

## Template A: Clean Textless Master Keyframe (`KEYFRAME_CLEAN`)

- **Purpose**: The SINGLE canonical reference image for BOTH slide editions (B–E, Variant R & Variant J) AND video generation (F).
- **Aspect Ratio**: `16:9`
- **Image References**: None (first generation in the lesson pipeline).
- **Hard Constraints**:
  - **ZERO text, ZERO logos, ZERO typography, ZERO UI overlays, ZERO watermarks** anywhere in the frame.
  - **Mandatory Direct Camera Eye Contact (Rule #16)**: The subject must look straight into the camera lens with unbroken direct eye contact so the learner feels addressed directly. Sideways glances, looking off-camera, or looking toward other staff are strictly forbidden.
  - **Authentic Lived-In Background Life (Rule #16 — No Empty Ghost Towns)**: Always include natural, softly blurred background activity in shallow depth-of-field bokeh (passersby, other customers, travelers rolling suitcases, or subtle distant staff movement) so the venue feels like real everyday Japan.
  - Real-world background environmental signage (if present) must remain softly out of focus (shallow depth-of-field bokeh) with no added graphic overlays.
  - Reserve clean open negative space on one side of the frame (typically upper-left or upper-right) so downstream `SLIDE_COVER` and `SLIDE_CHALLENGE` can place restrained typography/cards without obscuring faces.

### Fixed Variable Slots
- `{{LOCATION}}`: Specific Japanese venue, architectural details, and background atmosphere.
- `{{CHARACTER_DESC}}`: Subject(s), age range, posture, expression, wardrobe, and locked direct gaze straight into the camera lens (Rule #16).
- `{{PROPS}}`: Authentic scene-specific real-world objects grounded in the lesson.
- `{{LIGHTING}}`: Time of day, direction, softness, and color temperature of natural Japanese daylight.
- `{{CAMERA_LENS}}`: Default — `35mm cinema lens, f/2.0 shallow depth of field, eye-level natural framing, natural Japanese daylight, subtle film grain`.

### Prompt Template (`KEYFRAME_CLEAN`)

```text
Editorial live-action photograph in the style of Casa BRUTUS and Kinfolk magazine, 16:9 widescreen composition.
Setting: {{LOCATION}}.
Subject: {{CHARACTER_DESC}}, maintaining unbroken direct eye contact straight into the camera lens.
Props & environment details: {{PROPS}}. Authentic lived-in Japanese background life softly blurred in shallow depth-of-field bokeh (natural passersby, other guests/shoppers, travelers rolling suitcases, or subtle distant staff movement — never an empty ghost town).
Lighting & color: {{LIGHTING}}. Balanced, natural skin tones, muted architectural neutrals, authentic Japanese atmosphere.
Camera: {{CAMERA_LENS}}. Clean open negative space in the upper frame for balanced editorial composition.
Strict constraints: Photorealistic live-action photography only, real human appearance, no anime or illustration style. Mandatory Rule #16 eye contact: subject MUST maintain unbroken direct eye contact straight into the camera lens (NO sideways glance, NO looking away from the camera, NO looking at off-screen staff). ZERO text, ZERO logos, ZERO typography, ZERO UI overlays, ZERO watermarks, ZERO readable name tags anywhere in the image. Keep any distant environmental signage softly blurred in natural bokeh.
```

---

## Template B: Editorial Cover Slide (`SLIDE_COVER` — Variant R & Variant J)

- **Purpose**: Lesson opening cover slide with restrained magazine-grade typography layered cleanly over `KEYFRAME_CLEAN`. Always generate **both** Variant R and Variant J from the same `KEYFRAME_CLEAN`.
- **Aspect Ratio**: `16:9`
- **Image References**: `[KEYFRAME_CLEAN]` (mandatory for both variants).
- **Hard Constraints**:
  - Preserve the exact subject, wardrobe, lighting, and location of `KEYFRAME_CLEAN`.
  - Add **only** the specified typography elements in the open negative space.
  - Zero extra icons, zero progress badges, zero drop-shadow boxes, zero decorative borders.

### Fixed Variable Slots
- `{{NN}}`: Two-digit lesson number (e.g., `01`–`08`).
- `{{TITLE_ROMAJI}}`: Romaji lesson title (for Variant R primary headline).
- `{{TITLE_KANA}}`: Hiragana/katakana reading (for Variant R small sub-line).
- `{{TITLE_JA}}`: Kana/Kanji lesson title (for Variant J primary headline).
- `{{TITLE_EN}}`: Concise English subtitle.
- `{{NEGATIVE_SPACE_PLACEMENT}}`: e.g., `upper-left open negative space` or `upper-right open negative space`.

### Prompt Template — Variant R (`SLIDE_COVER_R` — Romaji Primary + Small Hiragana)

```text
Using the referenced KEYFRAME_CLEAN photograph as the exact base image, preserve the subject, lighting, wardrobe, and background unchanged, and add restrained Casa BRUTUS / Kinfolk editorial typography cleanly placed in the {{NEGATIVE_SPACE_PLACEMENT}} (never overlapping faces):
- Small uppercase tracking eyebrow: "TABI+ | LESSON {{NN}}"
- Clean modern sans-serif primary headline in Romaji: "{{TITLE_ROMAJI}}"
- Small, delicate Japanese hiragana/kana line directly beneath: "{{TITLE_KANA}}"
- Subtle understated English subtitle below: "{{TITLE_EN}}"
Use crisp high-contrast minimal typography with subtle natural readability over the background (no opaque boxes, no drop-shadow stickers, no badges, no extra icons, no additional text anywhere else in the frame). Render all Romaji macrons and Japanese characters accurately verbatim.
```

### Prompt Template — Variant J (`SLIDE_COVER_J` — Kana/Kanji Edition)

```text
Using the referenced KEYFRAME_CLEAN photograph as the exact base image, preserve the subject, lighting, wardrobe, and background unchanged, and add restrained Casa BRUTUS / Kinfolk editorial typography cleanly placed in the {{NEGATIVE_SPACE_PLACEMENT}} (never overlapping faces):
- Small uppercase tracking eyebrow: "TABI+ | LESSON {{NN}}"
- Clean modern Japanese sans-serif headline: "{{TITLE_JA}}"
- Subtle understated English subtitle directly below: "{{TITLE_EN}}"
Use crisp high-contrast minimal typography with subtle natural readability over the background (no opaque boxes, no drop-shadow stickers, no badges, no extra icons, no additional text anywhere else in the frame). Render all Japanese characters accurately verbatim.
```

---

## Template C: 3-Vignette Survival Phrases (`SLIDE_PHRASES` — Variant R & Variant J)

- **Purpose**: Visual memory anchor for the lesson's 3 core survival phrases from Layer 1. Always generate **both** Variant R and Variant J from the same `KEYFRAME_CLEAN`.
- **Aspect Ratio**: `16:9`
- **Image References**: `[KEYFRAME_CLEAN]` (mandatory for location, lighting, and character continuity).
- **Hard Constraints**:
  - 3 equal-width vertical photographic vignettes arranged side-by-side with thin, clean white/off-white editorial gutters.
  - Each vignette carries **one** clean frosted translucent pill at the lower third.
    - **Variant R**: Crisp **Romaji** as the large primary line + **small hiragana** directly below + subtle English gloss.
    - **Variant J**: Crisp **Japanese Kana/Kanji** as the primary line + subtle English gloss.
  - No cartoon icons, no cluttered grammar boxes, no extra explanatory paragraphs.

### Fixed Variable Slots
- `{{VIGNETTE_1_SCENE}}`, `{{VIGNETTE_2_SCENE}}`, `{{VIGNETTE_3_SCENE}}`: Concrete real-world micro-moments matching the lesson setting and `KEYFRAME_CLEAN` continuity.
- `{{ROMAJI_1}}`, `{{ROMAJI_2}}`, `{{ROMAJI_3}}`: Exact verbatim Romaji survival phrases from Layer 1.
- `{{KANA_1}}`, `{{KANA_2}}`, `{{KANA_3}}`: Exact verbatim hiragana/kana survival phrases from Layer 1 (used as small sub-line in Variant R and primary text in Variant J for true-A1 kana lessons, or paired with Kana/Kanji `{{JA_1..3}}` where applicable).
- `{{JA_1}}`, `{{JA_2}}`, `{{JA_3}}`: Exact verbatim Kana/Kanji survival phrases for Variant J.
- `{{SUB_1}}`, `{{SUB_2}}`, `{{SUB_3}}`: Compact English glosses placed subtly at the bottom of each translucent pill.

### Prompt Template — Variant R (`SLIDE_PHRASES_R` — Romaji Primary + Small Hiragana)

```text
Create a 16:9 editorial 3-panel vertical triptych photograph maintaining exact location, natural Japanese daylight, color palette, and character/wardrobe continuity from the referenced KEYFRAME_CLEAN image. Separate the 3 side-by-side photographic vignettes with thin, crisp off-white gutters:
- Left vignette: {{VIGNETTE_1_SCENE}}. Near the bottom, place a minimal frosted-glass translucent pill with crisp dark primary Romaji text: "{{ROMAJI_1}}", small subtle hiragana underneath: "{{KANA_1}}", and tiny English gloss below: "{{SUB_1}}".
- Center vignette: {{VIGNETTE_2_SCENE}}. Near the bottom, place a matching frosted-glass translucent pill with primary Romaji text: "{{ROMAJI_2}}", small subtle hiragana underneath: "{{KANA_2}}", and tiny English gloss below: "{{SUB_2}}".
- Right vignette: {{VIGNETTE_3_SCENE}}. Near the bottom, place a matching frosted-glass translucent pill with primary Romaji text: "{{ROMAJI_3}}", small subtle hiragana underneath: "{{KANA_3}}", and tiny English gloss below: "{{SUB_3}}".
Casa BRUTUS / Kinfolk editorial photography aesthetic, 35mm cinema look, photorealistic real humans. Render every Romaji letter and Japanese character verbatim with zero typos, zero extra titles, zero badges, and zero decorative clutter.
```

### Prompt Template — Variant J (`SLIDE_PHRASES_J` — Kana/Kanji Edition)

```text
Create a 16:9 editorial 3-panel vertical triptych photograph maintaining exact location, natural Japanese daylight, color palette, and character/wardrobe continuity from the referenced KEYFRAME_CLEAN image. Separate the 3 side-by-side photographic vignettes with thin, crisp off-white gutters:
- Left vignette: {{VIGNETTE_1_SCENE}}. Near the bottom, place a minimal frosted-glass translucent pill with crisp dark Japanese text: "{{JA_1}}" and subtle smaller English underneath: "{{SUB_1}}".
- Center vignette: {{VIGNETTE_2_SCENE}}. Near the bottom, place a matching frosted-glass translucent pill with: "{{JA_2}}" and subtle smaller English underneath: "{{SUB_2}}".
- Right vignette: {{VIGNETTE_3_SCENE}}. Near the bottom, place a matching frosted-glass translucent pill with: "{{JA_3}}" and subtle smaller English underneath: "{{SUB_3}}".
Casa BRUTUS / Kinfolk editorial photography aesthetic, 35mm cinema look, photorealistic real humans. Render every Japanese character verbatim with zero typos, zero extra titles, zero badges, and zero decorative clutter.
```

---

## Template D: 4-Panel Cinematic Roleplay (`SLIDE_ROLEPLAY` — Variant R & Variant J)

- **Purpose**: 2x2 cinematic film-still sequence illustrating the complete Layer 1 true-A1 dialogue. Always generate **both** Variant R and Variant J from the same `KEYFRAME_CLEAN`.
- **Aspect Ratio**: `16:9`
- **Image References**: `[KEYFRAME_CLEAN]` (mandatory for exact actor, uniform, traveler wardrobe, and venue lock).
- **Hard Constraints**:
  - 2x2 grid of 4 widescreen cinema film stills separated by thin, crisp off-white gutters.
  - Left-to-right, top-to-bottom progression (Panel 1 → Panel 2 → Panel 3 → Panel 4).
  - Clean, understated translucent/white editorial dialogue bubbles positioned away from faces:
    - **Variant R**: Crisp **Romaji** as the large primary line + **small hiragana** directly below inside each bubble.
    - **Variant J**: Crisp **Japanese Kana/Kanji** verbatim inside each bubble.
  - Photorealistic film stills only — never manga or comic-book drawing style.

### Fixed Variable Slots
- `{{PANEL_1_SCENE}}` … `{{PANEL_4_SCENE}}`: Camera angle, blocking, gesture, and expression for each beat.
- `{{PANEL_1_ROMAJI}}` … `{{PANEL_4_ROMAJI}}`: Exact verbatim Romaji lines from Layer 1 `2. リアル会話`.
- `{{PANEL_1_KANA}}` … `{{PANEL_4_KANA}}`: Exact verbatim hiragana/kana lines from Layer 1 `2. リアル会話`.
- `{{PANEL_1_JA}}` … `{{PANEL_4_JA}}`: Exact verbatim Kana/Kanji lines for Variant J.

### Prompt Template — Variant R (`SLIDE_ROLEPLAY_R` — Romaji Primary + Small Hiragana)

```text
Create a 16:9 2x2 grid of 4 cinematic live-action film stills separated by thin, crisp off-white gutters, preserving the exact location, lighting, staff uniform, and traveler wardrobe from the referenced KEYFRAME_CLEAN photograph. Reading left-to-right, top-to-bottom:
- Panel 1 (Top-Left): {{PANEL_1_SCENE}}. Clean minimal editorial speech bubble away from faces with primary Romaji: "{{PANEL_1_ROMAJI}}" and small hiragana underneath: "{{PANEL_1_KANA}}".
- Panel 2 (Top-Right): {{PANEL_2_SCENE}}. Clean minimal editorial speech bubble away from faces with primary Romaji: "{{PANEL_2_ROMAJI}}" and small hiragana underneath: "{{PANEL_2_KANA}}".
- Panel 3 (Bottom-Left): {{PANEL_3_SCENE}}. Clean minimal editorial speech bubble away from faces with primary Romaji: "{{PANEL_3_ROMAJI}}" and small hiragana underneath: "{{PANEL_3_KANA}}".
- Panel 4 (Bottom-Right): {{PANEL_4_SCENE}}. Clean minimal editorial speech bubble away from faces with primary Romaji: "{{PANEL_4_ROMAJI}}" and small hiragana underneath: "{{PANEL_4_KANA}}".
35mm cinema lens, natural Japanese daylight, photorealistic live-action photography (never anime or comic art). Keep speech bubbles understated, sharp, and legible with every Romaji and Japanese character rendered verbatim and zero extra headers or badges.
```

### Prompt Template — Variant J (`SLIDE_ROLEPLAY_J` — Kana/Kanji Edition)

```text
Create a 16:9 2x2 grid of 4 cinematic live-action film stills separated by thin, crisp off-white gutters, preserving the exact location, lighting, staff uniform, and traveler wardrobe from the referenced KEYFRAME_CLEAN photograph. Reading left-to-right, top-to-bottom:
- Panel 1 (Top-Left): {{PANEL_1_SCENE}}. Clean minimal editorial speech bubble away from faces: "{{PANEL_1_JA}}".
- Panel 2 (Top-Right): {{PANEL_2_SCENE}}. Clean minimal editorial speech bubble away from faces: "{{PANEL_2_JA}}".
- Panel 3 (Bottom-Left): {{PANEL_3_SCENE}}. Clean minimal editorial speech bubble away from faces: "{{PANEL_3_JA}}".
- Panel 4 (Bottom-Right): {{PANEL_4_SCENE}}. Clean minimal editorial speech bubble away from faces: "{{PANEL_4_JA}}".
35mm cinema lens, natural Japanese daylight, photorealistic live-action photography (never anime or comic art). Keep speech bubbles understated, sharp, and legible with every Japanese character rendered verbatim and zero extra headers or badges.
```

---

## Template E: POV Speaking Challenge (`SLIDE_CHALLENGE` — Variant R & Variant J)

- **Purpose**: Live speaking-practice prompt slide putting the learner directly in first-person eye contact with the Japanese staff/interlocutor. Always generate **both** Variant R and Variant J from the same `KEYFRAME_CLEAN`.
- **Aspect Ratio**: `16:9`
- **Image References**: `[KEYFRAME_CLEAN]` (mandatory for both variants).
- **Hard Constraints**:
  - Direct first-person POV framing: the Japanese staff member looks warmly straight into the camera lens as if waiting for the learner to speak.
  - Restrained frosted-glass `MISSION` icon card placed in the open negative space (never overlapping the staff's face).
  - **Visual cues + 1-word target cue ONLY** — **NEVER print the full Japanese or Romaji model answer sentence** on the slide:
    - **Variant R**: Minimalist line icons + tiny 1-word Romaji/ABC cue with small hiragana (e.g., `Basu?` / `バス？`).
    - **Variant J**: Minimalist line icons + tiny 1-word Kana/Kanji cue (e.g., `バス？`).

### Fixed Variable Slots
- `{{POV_SUBJECT}}`: Exact eye-level POV framing of the Japanese staff member matching `KEYFRAME_CLEAN`.
- `{{MISSION_LABEL}}`: Short uppercase label (e.g., `MISSION 01`).
- `{{MISSION_VISUAL_CUES}}`: Minimalist monochrome line icons and visual cue layout (e.g., bus icon + location pin + `?`).
- `{{CUE_ROMAJI}}`: 1-word Romaji target cue (for Variant R, e.g., `Basu?`).
- `{{CUE_KANA}}`: 1-word small hiragana/katakana cue (for Variant R sub-line & Variant J, e.g., `バス？`).
- `{{CARD_PLACEMENT}}`: Open negative-space corner (e.g., `upper-left` or `upper-right`).

### Prompt Template — Variant R (`SLIDE_CHALLENGE_R` — Romaji Primary + Small Hiragana Cue)

```text
Using the referenced KEYFRAME_CLEAN photograph for exact location, natural Japanese daylight, and staff uniform continuity, create a 16:9 first-person POV live-action photograph:
Subject & framing: {{POV_SUBJECT}}, looking warmly and directly into the camera lens with an attentive, welcoming expression as if waiting for the viewer to speak. 35mm cinema lens, eye-level POV, shallow depth of field.
Overlay card: In the {{CARD_PLACEMENT}} open negative space (completely clear of the person's face), place a single compact, understated frosted-glass translucent card with a thin 1px white border:
- Tiny uppercase header: "{{MISSION_LABEL}}"
- Visual cues: {{MISSION_VISUAL_CUES}}
- Compact 1-word Romaji prompt cue below the icons: "{{CUE_ROMAJI}}" with tiny Japanese reading underneath: "{{CUE_KANA}}"
Strict constraints: Photorealistic live-action photography. Do NOT write any full Japanese or Romaji answer sentence on the card or anywhere in the image. Zero extra badges, zero timers, zero cluttered graphics.
```

### Prompt Template — Variant J (`SLIDE_CHALLENGE_J` — Kana/Kanji Cue Edition)

```text
Using the referenced KEYFRAME_CLEAN photograph for exact location, natural Japanese daylight, and staff uniform continuity, create a 16:9 first-person POV live-action photograph:
Subject & framing: {{POV_SUBJECT}}, looking warmly and directly into the camera lens with an attentive, welcoming expression as if waiting for the viewer to speak. 35mm cinema lens, eye-level POV, shallow depth of field.
Overlay card: In the {{CARD_PLACEMENT}} open negative space (completely clear of the person's face), place a single compact, understated frosted-glass translucent card with a thin 1px white border:
- Tiny uppercase header: "{{MISSION_LABEL}}"
- Visual cues: {{MISSION_VISUAL_CUES}}
- Compact 1-word Japanese cue below the icons: "{{CUE_KANA}}"
Strict constraints: Photorealistic live-action photography. Do NOT write any full Japanese sentence, romaji, or answer text on the card or anywhere in the image. Zero extra badges, zero timers, zero cluttered graphics.
```

---

## Template F: Live-Action POV Video — Cut 1 (0–10s) & Cut 2 (10–20s Last-Frame Extension)

- **Purpose**: Seamless 20-second photorealistic first-person POV speaking challenge video composed of two linked 10-second clips (Rule #2, Rule #3, Rule #4, Rule #14, Rule #16).
- **Hard Constraints**:
  1. **Cut 1 MUST start from `KEYFRAME_CLEAN`** (`image_references: [KEYFRAME_CLEAN]`). **NEVER** start from `SLIDE_COVER` or any image with text/UI.
  2. **Cut 2 MUST continue directly from Cut 1's last frame** (extracted via `ffmpeg -sseof -0.1 -i cut1.mp4 -frames:v 1 cut1_lastframe.png` or via `video_references: [cut1.mp4]`), locking identical actor, uniform, lighting, camera position, and background.
  3. **Real Japanese human** (photoreal live-action only).
  4. **ZERO English speech** — Japanese speech only during speaking beats, and natural silence during the student's listening window.
  5. **ZERO on-screen text**, zero subtitles, zero watermarks, zero UI overlays.
  6. **Explicit second-by-second blocking** required in both cuts.
  7. **Audio Post-Processing (Rule #3)**: Always strip video audio (`ffmpeg -an`) before web/slide integration and sync native Japanese MP3 tracks (generated via Chrome AI Studio / TTS) to guarantee 0% risk of foreign-language artifacts.
  8. **Unbroken Direct Camera Eye Contact (Rule #16 — TOP PRIORITY)**: The Japanese interlocutor **MUST** maintain unbroken direct eye contact straight into the camera lens for the **entire shot** — during the opening greeting (`0–3s`), during the silent listening beat (`3–8s`), and during the nod/response/transition (`8–10s` and throughout Cut 2). Sideways glances, looking away from the camera, or looking at other staff are strictly forbidden; even during hand gestures, the actor's eyes stay locked straight onto the camera lens.
  9. **Conversational Camera Distance — Bust-Up 1m Framing (Rule #16)**: Wide-composition `KEYFRAME_CLEAN` is for cover slides; POV videos (`VIDEO_CUT_1` / `VIDEO_CUT_2`) and challenge reference cuts **MUST** frame the speaker close at **chest-up bust-up (`medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level`)**. Never generate a POV speaking clip from a distant wide shot.
  10. **Authentic Lived-In Background Life (Rule #16 — No Empty Ghost Towns)**: Never generate an empty, lifeless venue. Always include natural, subtle movement of passersby, other guests, travelers rolling suitcases, or background staff softly out of focus in shallow depth-of-field bokeh to preserve real Japanese atmosphere without distracting from the foreground speaker.

### Fixed Variable Slots — Cut 1 (0–10s)
- `{{LOCATION_LIGHTING}}`: Venue and natural lighting matching `KEYFRAME_CLEAN`.
- `{{ACTOR_CONTINUITY}}`: Exact actor and wardrobe continuity from `KEYFRAME_CLEAN`.
- `{{CUT1_0_3S_ACTION}}`: Opening greeting / visual cue (`0–3s`).
- `{{CUT1_3_8S_ACTION}}`: Silent listening beat for the learner's 5-second response (`3–8s`).
- `{{CUT1_8_10S_ACTION}}`: Recognition nod and physical gesture/transition pose held cleanly at `10s` (`8–10s`).

### Prompt Template (`VIDEO_CUT_1` — 0–10s)

```text
First-person POV live-action video continuing from the referenced KEYFRAME_CLEAN subject/setting (reframed tight to chest-up bust-up — medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level; never a distant wide shot), 16:9 widescreen, subtle natural handheld micro-movement.
Setting & lighting: {{LOCATION_LIGHTING}}, with authentic lived-in Japanese background life softly blurred in shallow depth-of-field bokeh (natural movement of distant passersby, other customers, travelers rolling suitcases, or subtle background staff — never an empty ghost town).
Subject: {{ACTOR_CONTINUITY}} — a real Japanese person, photorealistic live-action footage, maintaining unbroken direct eye contact straight into the camera lens for the entire 10-second shot.
Second-by-second blocking:
- 0–3s: {{CUT1_0_3S_ACTION}} (eyes locked straight into the camera lens throughout the greeting).
- 3–8s: {{CUT1_3_8S_ACTION}} (silent listening beat: actor remains completely silent, maintaining unbroken direct eye contact straight into the camera lens with natural blinking and a gentle encouraging nod while waiting for the viewer to speak).
- 8–10s: {{CUT1_8_10S_ACTION}} (keep eyes locked straight into the camera lens during the nod/response and hold the clean transition gesture steadily through second 10 for seamless continuation).
Strict constraints: Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during greeting, during the 3–8s silent listening beat, and during the nod/response) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff. Keep authentic lived-in background life (softly blurred passersby, other guests, or subtle distant staff movement in shallow-DOF bokeh — never an empty ghost town). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

### Fixed Variable Slots — Cut 2 (10–20s Last-Frame Extension)
- `{{CUT2_10_13S_ACTION}}`: Immediate seamless continuation from Cut 1's ending gesture (`10–13s`).
- `{{CUT2_13_18S_ACTION}}`: Secondary prop interaction / follow-up listening beat (`13–18s`).
- `{{CUT2_18_20S_ACTION}}`: Warm reassuring nod / polite closing beat (`18–20s`).

### Prompt Template (`VIDEO_CUT_2` — 10–20s Last-Frame Extension)

```text
Seamless direct continuation from the exact final frame of Cut 1 (identical real Japanese actor, uniform, lighting, camera angle, depth of field, and background — zero jump cut, zero wardrobe or lighting shift), 16:9 widescreen, medium close-up (bust-up), 50mm lens, 1m face-to-face conversational distance, centered eye-level POV.
Second-by-second blocking:
- 0–3s (timeline 10–13s): {{CUT2_10_13S_ACTION}} (eyes remain locked straight into the camera lens throughout).
- 3–8s (timeline 13–18s): {{CUT2_13_18S_ACTION}} (maintain unbroken direct eye contact straight into the camera lens throughout the silent listening beat and nod).
- 8–10s (timeline 18–20s): {{CUT2_18_20S_ACTION}} (maintain unbroken direct eye contact straight into the camera lens through the warm nod and closing beat).
Strict constraints: Maintain 100% visual continuity with Cut 1's last frame. Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during speaking, during the silent listening beat, and during the nod/response) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff. Keep authentic lived-in background life (softly blurred passersby, other guests, or subtle distant staff movement in shallow-DOF bokeh — never an empty ghost town). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```
