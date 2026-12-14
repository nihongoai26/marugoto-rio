# TABI+（旅の日本語）Layer 1.5 — Reusable Production Prompt Architecture (`PROMPT_TEMPLATES.md`)

> **Mandatory Gates (Rule #14, Rule #15 & Rule #16)**:
> - **Rule #14**: No image or video asset for TABI+ (L01–L08) may be generated via ad-hoc prompting. Every lesson must first instantiate a concrete Layer 1.5 spec (`docs/tabi_plus/Lxx_STORYBOARD_AND_PROMPTS.md`) derived strictly from `docs/tabi_plus/L1_SCRIPTS_L01_L08.md` and the reusable templates in this file.
> - **Rule #15**: Every static slide (Slides 1–4: Templates B, C, D, E) **must** be generated in **two paired editions** from the exact same `KEYFRAME_CLEAN`:
>   - **Variant R (Romaji Edition — ABC Primary)**: Large, clear **Romaji** as the primary reading line + **small hiragana** directly below (for zero-beginner travelers who have not learned kana yet).
>   - **Variant J (Kana/Kanji Edition)**: Clean **Japanese Kana/Kanji** as the primary reading line (for learners practicing Japanese script).
>   - Web deliverables (Layer 4) must always provide a 1-tap **`ABC / かな / 漢字`** script toggle.
> - **Rule #16 — 「リアルだったらどうか（Zero-Uncanny Reality Standard）」**: Before generating ANY POV video or challenge cut, verify all 6 reality gates: (1) **Natural unbroken direct eye contact** straight into the camera lens throughout speaking and waiting (with natural blinking, nodding, breathing — zero sideways glances or stiff staring), (2) **1m conversational bust-up distance** (`medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level`; reserve wide `KEYFRAME_CLEAN` for cover slides), (3) **Authentic lived-in background life** (soft-bokeh passersby, other guests, travelers with suitcases, staff motion, and subtle room tone — never an empty ghost town), (4) **Authentic real-world Japanese details** (realistic counter fixtures, registers, menus, uniforms, and natural lighting — never a sterile artificial set), (5) **Living 2.5–8s silent listening beat** (never frozen like a still image — genuine attentive presence while waiting for the learner to speak), and (6) **Native Lip-Synced Video Audio + Room Tone Preserved (`ffmpeg -an` + Separate TTS Dubbing STRICTLY FORBIDDEN)** — real-world POV videos MUST play the video model's own lip-synced Japanese voice + authentic venue ambient room tone directly (AAC audio stream kept & normalized to `-16 LUFS`; TTS MP3 is strictly reserved for off-camera learner model answers and static text rows).

## Global Visual Craft & Non-Negotiable Constraints

All templates (A–F) inherit these global standards across L01–L08:

1. **Slide Master (`KEYFRAME_CLEAN`, ③ 35mm Wide) vs. Video Master (`POV_POSTER_1M`, ④ 50mm 1m Bust-Up)**: Every lesson generates ③ `KEYFRAME_CLEAN` (35mm wide, textless) for both editions (Variant R & Variant J) of all 4 editorial slides (Templates B–E), and generates ④ `POV_POSTER_1M` (`assets/img/tabi_l0x_pov_poster.jpg`, 50mm 1m bust-up) for live-action POV video Cut 1 (Template F), which **must** reference `[POV_POSTER_1M, STORYBOARD_6FRAME_20S]` (`["tabi_l0x_pov_poster.jpg", "TABI_Plus_L0X_Storyboard_20s.jpg"]`). Never feed a 35mm wide `KEYFRAME_CLEAN` cover shot, `SLIDE_COVER`, or any UI-overlaid image into Veo 3.1.
2. **True Zero-Beginner A1 Discipline (Rule #15)**: For L01–L04, every rendered phrase must be an ultra-short 3–5 word A1 utterance with zero verb conjugations (no te-form, no `〜たいんですが`, no `〜てもいいですか`).
3. **Dual-Edition Slide Parity (Variant R + Variant J)**: Always generate **Variant R (Romaji primary + small hiragana)** and **Variant J (Kana/Kanji)** as a matched pair referencing the identical `KEYFRAME_CLEAN`, preserving identical visual composition, lighting, and character continuity.
4. **Editorial Aesthetic**: Casa BRUTUS / Kinfolk magazine photography sensibility — natural Japanese daylight, understated architectural composition, authentic textures, 35mm cinema optics, warm neutral color grading. Zero flat 2D PowerPoint boxes, zero neon SaaS badges, zero AI-template clutter.
5. **Photoreal Real Japanese Humans**: All characters (airport/hotel/shop staff and recurring traveler) must be realistic, ordinary, natural-looking people in real Japanese environments — never anime, cartoon, or overly airbrushed illustrations.
6. **Recurring Traveler Continuity**: Late-20s solo traveler wearing a clean white T-shirt under an olive-green overshirt and carrying a compact charcoal-gray daypack.
7. **Aspect Ratio**: `16:9` widescreen across all slides and video clips.
8. **Exact Layer 1 Verbatim Text**: Any Romaji or Japanese text rendered on Templates B, C, D, or E must match `docs/tabi_plus/L1_SCRIPTS_L01_L08.md` character-for-character.
9. **Zero Personal Names**: Never include personal names in prompts, visible badges, name tags, or on-screen text.
10. **Zero English Speech & Native Lip-Synced Video Audio Mandatory**: Video prompts must specify the exact verbatim Japanese spoken line during speaking beats plus strict vocal silence with quiet ambient room tone during the learner's turn (zero English, zero gibberish, zero second unscripted sentence, zero on-screen text/subtitles). **NEVER strip video audio (`ffmpeg -an`) or dub a separate TTS MP3 over an on-camera POV speaker** — always verify the generated audio track and preserve the native lip-synced AAC audio + room tone (`-c:a aac -b:a 96k -ac 1 -af "loudnorm=I=-16:TP=-1.5:LRA=11"`). Use TTS MP3 strictly for off-camera learner model answers and static text rows.
11. **「リアルだったらどうか」Zero-Uncanny Reality Standard (Rule #16)**: Every POV video and challenge cut must pass the 6-point reality checklist — (1) natural unbroken direct camera-lens eye contact with blinking/nodding/breathing (no sideways glances or rigid staring), (2) tight chest-up 1m conversational distance (`medium close-up, 50mm lens, centered eye-level`; wide `KEYFRAME_CLEAN` is for cover slides only), (3) lived-in blurred background life with passersby/guests/staff motion and natural room tone (no empty ghost towns), (4) authentic real-world Japanese venue props, registers, menus, uniforms, and lighting (no sterile sets), (5) a living, non-frozen 2.5–8s silent listening beat, and (6) **native lip-synced video audio + venue room tone preserved** (動画の音声剥がし `-an` ＋別TTS音声の後当ては完全禁止).

---

## Asset Dependency Graph (Per Lesson)

```text
Layer 1 SSOT (L1_SCRIPTS_L01_L08.md — True A1)
        │
        ▼
Layer 1.5 Spec (Lxx_STORYBOARD_AND_PROMPTS.md)
        │
        ▼
[② STORYBOARD_6FRAME_20S] (TABI_Plus_L0X_Storyboard_20s.jpg)
   ├──► [③ Template A] KEYFRAME_CLEAN (16:9 35mm wide, ZERO text / ZERO UI — slide master only)
   │       ├──► [Template B] SLIDE_COVER      ─► Variant R (Romaji+hiragana) & Variant J (Kana/Kanji)
   │       ├──► [Template C] SLIDE_PHRASES    ─► Variant R (Romaji+hiragana) & Variant J (Kana/Kanji)
   │       ├──► [Template D] SLIDE_ROLEPLAY   ─► Variant R (Romaji+hiragana) & Variant J (Kana/Kanji)
   │       └──► [Template E] SLIDE_CHALLENGE  ─► Variant R (ABC cue)         & Variant J (Kana/Kanji cue)
   └──► [④ POV_POSTER_1M] (assets/img/tabi_l0x_pov_poster.jpg — 16:9 50mm 1m bust-up POV poster)
           └──► [Template F-1] VIDEO_CUT_1    (image_references: [POV_POSTER_1M, STORYBOARD_6FRAME_20S], 0–10s)
                      │
                      ▼ (ffmpeg -sseof -0.1 last-frame extract / video_references)
                [Template F-2] VIDEO_CUT_2    (10–20s — # MANDATORY 2-cut (~16-22s) 2-turn seamless assembly (10s 1-turn shortcuts forbidden!))
```

---

## Template A: Clean Textless Master Keyframe (`KEYFRAME_CLEAN`)

- **Purpose**: The canonical 35mm wide textless reference image for BOTH slide editions (B–E, Variant R & Variant J) and character/venue continuity into ④ `POV_POSTER_1M` (never fed directly into Veo 3.1 video generation F).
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

- **Purpose**: Seamless 20-second photorealistic first-person POV speaking challenge video composed of two linked 10-second clips governed by **Rule #16 「リアルだったらどうか（Zero-Uncanny Reality Standard）」** alongside Rules #2, #3, #4, and #14.

### Mandatory 6-Point Pre-Generation Reality Checklist (Rule #16 — 「リアルだったらどうか」)
Verify **all 6 gates** before generating ANY POV video or challenge reference cut:
1. **常時カメラ目線（自然な直視 / Natural Unbroken Direct Eye Contact）**: Eyes stay locked straight into the camera lens throughout speaking and silent waiting — never looking sideways, away from the camera, or at other staff — while avoiding unnatural stiffness through natural blinking, gentle nodding, and calm breathing.
2. **会話距離（バストアップ約1m / 1m Conversational Bust-Up Distance）**: Wide-composition `KEYFRAME_CLEAN` is for cover slides; POV videos and challenge cuts **MUST** frame the speaker close at real counter-conversation distance (**chest-up bust-up: `medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level`**) — never a distant wide shot.
3. **背景の生活感（無人空間の禁止 / Authentic Lived-In Background Life）**: Never render an empty ghost town. Every airport, hotel, konbini, cafe, restaurant, and station background **MUST** contain softly blurred passersby, other customers/guests, travelers rolling suitcases, subtle background staff motion in shallow-DOF bokeh, and natural ambient room tone.
4. **日本の実在ディテール（Authentic Real-World Japanese Details）**: Counter fixtures, POS/IC card readers, menus, uniforms, and lighting must look genuinely lived-in and faithful to real everyday Japan — never a sterile, artificial studio set.
5. **生きた待ち時間（2.5〜8秒の無音ビート / Living Silent Listening Beat）**: During the silent listening window while the learner speaks aloud, the frame must **never** freeze like a still photo — show natural breathing, micro-movements, blinking, and an attentive, receptive presence genuinely waiting for the viewer's reply.
6. **「動画の音声剥がし（`-an`）＋別TTS音声の後当て」完全禁止（Native Lip-Synced Audio + Room Tone Mandatory）**: 実写POV動画は必ず **動画モデル（Veo 3.1等）が生成した本人のリップシンク音声＋現場環境音（AAC音声トラック保持）** をそのまま鳴らす。口の動きと別音声がズレ、現場の空気感も消える `-an` 無音化＋別TTS MP3の後当ては一切しない（TTS MP3 を使うのは画面外の生徒側模範解答や静止テキスト行のみ）。

### Technical Hard Constraints
1. **Cut 1 MUST start from ④ 1m Bust-Up POV Poster + ② 6-Frame 20s Storyboard** (`image_references: [POV_POSTER_1M, STORYBOARD_6FRAME_20S]`, i.e., `["tabi_l0x_pov_poster.jpg", "TABI_Plus_L0X_Storyboard_20s.jpg"]`). **NEVER** feed the 35mm wide `KEYFRAME_CLEAN` cover shot, `SLIDE_COVER`, or any image with text/UI into Veo 3.1, and **`# MANDATORY 2-cut (~16-22s) 2-turn seamless assembly (10s 1-turn shortcuts forbidden!)`** applies to every lesson.
2. **Cut 2 MUST continue directly from Cut 1's last frame** (extracted via `ffmpeg -sseof -0.1 -i cut1.mp4 -frames:v 1 cut1_lastframe.png` or via `video_references: [cut1.mp4]`), locking identical actor, uniform, lighting, camera position, and background.
3. **Real Japanese human** (photoreal live-action only).
4. **Exact Scripted Japanese Speech + Quiet Ambient Room Tone** — specify exact verbatim Japanese dialogue in the speaking window (`0–2.5s`) and strict vocal silence (`lips gently closed, zero speech`) with subtle venue ambient room tone during the learner's response window (`2.5–8s`). Zero English, zero gibberish.
5. **ZERO on-screen text**, zero subtitles, zero watermarks, zero UI overlays.
6. **Explicit second-by-second blocking** required in both cuts.
7. **Audio Verification & Web Optimization (Rule #3 & Rule #16 — NEVER `-an`!)**: Always verify the generated audio stream (`ffprobe` + speech transcription/waveform check; regenerate if wrong line/gibberish appears) and encode for Web **preserving the native AAC audio track** (`-c:a aac -b:a 96k -ac 1 -af "loudnorm=I=-16:TP=-1.5:LRA=11" -movflags +faststart`). **NEVER strip audio with `ffmpeg -an` and NEVER dub a separate TTS MP3 over the POV video.**

### Fixed Variable Slots — Cut 1 (0–10s)
- **Image Refs**: `["tabi_l0x_pov_poster.jpg", "TABI_Plus_L0X_Storyboard_20s.jpg"]` (`[POV_POSTER_1M, STORYBOARD_6FRAME_20S]`)
- `{{LOCATION_LIGHTING}}`: Venue, authentic real-world Japanese props/fixtures, and natural lighting matching `POV_POSTER_1M` (`tabi_l0x_pov_poster.jpg`).
- `{{ACTOR_CONTINUITY}}`: Exact actor and wardrobe continuity from `POV_POSTER_1M` and `STORYBOARD_6FRAME_20S`.
- `{{CUT1_0_3S_ACTION}}`: Opening greeting / visual cue (`0–3s`).
- `{{CUT1_3_8S_ACTION}}`: Living silent listening beat for the learner's 5-second response (`3–8s`).
- `{{CUT1_8_10S_ACTION}}`: Recognition nod and physical gesture/transition pose held cleanly at `10s` (`8–10s`).

### Prompt Template (`VIDEO_CUT_1` — 0–10s | Image Refs: `[POV_POSTER_1M, STORYBOARD_6FRAME_20S]`)

```text
First-person POV live-action video continuing from the referenced 1m bust-up POV_POSTER_1M (tabi_l0x_pov_poster.jpg) and 6-frame 20s storyboard (STORYBOARD_6FRAME_20S / TABI_Plus_L0X_Storyboard_20s.jpg) (framed tight at chest-up bust-up: medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level — never a distant wide shot), 16:9 widescreen, subtle natural handheld micro-movement.
Setting & lighting: {{LOCATION_LIGHTING}}, with authentic real-world Japanese venue details (realistic counter fixtures, registers, menus, and natural lighting — never a sterile artificial set) and lived-in background life softly blurred in shallow depth-of-field bokeh (natural movement of distant passersby, other customers, travelers rolling suitcases, or subtle background staff — never an empty ghost town) plus subtle natural room tone.
Subject: {{ACTOR_CONTINUITY}} — a real Japanese person, photorealistic live-action footage, maintaining natural, unbroken direct eye contact straight into the camera lens for the entire 10-second shot (with natural blinking, calm breathing, and micro-expressions — never stiff or frozen).
Second-by-second blocking:
- 0–3s: {{CUT1_0_3S_ACTION}} (eyes locked naturally straight into the camera lens throughout the greeting).
- 3–8s: {{CUT1_3_8S_ACTION}} (living silent listening beat — never frozen like a still image: actor remains completely silent while maintaining natural, unbroken direct eye contact straight into the camera lens with natural blinking, calm breathing, subtle posture micro-movement, and a gentle encouraging nod as if genuinely listening to the viewer speak).
- 8–10s: {{CUT1_8_10S_ACTION}} (keep eyes locked straight into the camera lens during the nod/response and hold the clean transition gesture steadily through second 10 for seamless continuation).
Strict constraints: Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 ("Is this how real life feels?" 5-point reality lock): (1) unbroken direct eye contact straight into the camera lens for the ENTIRE shot with natural blinking/breathing — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; (2) tight chest-up bust-up framing (medium close-up, 50mm lens, 1m conversational distance, centered eye-level); (3) authentic lived-in background life in soft bokeh with subtle room tone — NEVER an empty ghost town; (4) realistic everyday Japanese props and lighting — NEVER sterile; (5) living, non-frozen 3–8s silent waiting beat. Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

### Fixed Variable Slots — Cut 2 (10–20s Last-Frame Extension)
- `{{CUT2_10_13S_ACTION}}`: Immediate seamless continuation from Cut 1's ending gesture (`10–13s`).
- `{{CUT2_13_18S_ACTION}}`: Secondary prop interaction / living follow-up listening beat (`13–18s`).
- `{{CUT2_18_20S_ACTION}}`: Warm reassuring nod / polite closing beat (`18–20s`).

### Prompt Template (`VIDEO_CUT_2` — 10–20s Last-Frame Extension)

```text
Seamless direct continuation from the exact final frame of Cut 1 (identical real Japanese actor, uniform, authentic Japanese counter props, lighting, camera angle, depth of field, and lived-in softly blurred background — zero jump cut, zero wardrobe or lighting shift), 16:9 widescreen, medium close-up (bust-up), 50mm lens, 1m face-to-face conversational distance, centered eye-level POV.
Second-by-second blocking:
- 0–3s (timeline 10–13s): {{CUT2_10_13S_ACTION}} (eyes remain naturally locked straight into the camera lens throughout).
- 3–8s (timeline 13–18s): {{CUT2_13_18S_ACTION}} (living, non-frozen silent listening beat: maintain natural unbroken direct eye contact straight into the camera lens with natural blinking, calm breathing, and an attentive nod).
- 8–10s (timeline 18–20s): {{CUT2_18_20S_ACTION}} (maintain natural unbroken direct eye contact straight into the camera lens through the warm nod and closing beat).
Strict constraints: Maintain 100% visual continuity with Cut 1's last frame. Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 ("Is this how real life feels?" 5-point reality lock): (1) unbroken direct eye contact straight into the camera lens for the ENTIRE shot with natural blinking/breathing — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; (2) tight chest-up bust-up framing (medium close-up, 50mm lens, 1m conversational distance, centered eye-level); (3) authentic lived-in background life in soft bokeh with subtle room tone — NEVER an empty ghost town; (4) realistic everyday Japanese props and lighting — NEVER sterile; (5) living, non-frozen silent waiting beat. Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```
