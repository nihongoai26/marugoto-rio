# TABI+（旅の日本語）Layer 1.5 — L01 Storyboard & Ready-to-Run Prompts

> **Traceability**:
> - **Layer 0**: `docs/tabi_plus/L0_CURRICULUM.md` (`L01: 空港・市内移動`)
> - **Layer 1 SSOT**: `docs/tabi_plus/L1_SCRIPTS_L01_L08.md` (`L01` — `〜は どこですか？` / `〜まで`)
> - **Templates**: `docs/tabi_plus/PROMPT_TEMPLATES.md` (Templates A–F)
> - **Governance**: `docs/PRODUCTION_RULES.md` (Rules #1–#14)

---

## 1. Visual Bible (L01 Continuity Lock)

All L01 slides and video clips must lock to this single visual bible so the learner experiences one cohesive morning arrival at Haneda Airport.

| Dimension | Locked L01 Specification |
| :--- | :--- |
| **Location** | Haneda Airport Terminal 3 Arrivals Concourse — bright, airy glass-walled arrival hall with warm Japanese architectural wood-and-stone information counter, polished pale tile floors, and distant softly blurred railway concourse wayfinding. |
| **Lighting & Palette** | Soft morning natural Japanese daylight streaming diagonally through tall terminal windows. Casa BRUTUS / Kinfolk editorial grading: warm off-whites, muted slate/navy, natural wood tones, soft architectural shadows, authentic skin tones. |
| **Character A (Airport Staff)** | Late-20s to early-30s Japanese airport information counter staff member. Calm, approachable expression, neat navy-blue tailored airport uniform jacket, crisp white collared shirt, understated burgundy/slate neckerchief, small blank/unreadable lanyard (strictly zero personal names). |
| **Character B (Recurring Traveler)** | Late-20s solo traveler (seen in 3rd-person slides B/C/D): clean white T-shirt under an olive-green overshirt, compact charcoal-gray daypack, minimalist matte carry-on rolling suitcase. |
| **Key Props** | Green-and-silver Suica IC transit card, neatly folded Tokyo rail transit map on the counter, sleek minimalist carry-on suitcase, subtle out-of-focus overhead Haneda Keikyu Line / Tokyo Monorail wayfinding signage in the deep background. |
| **Camera & Optics** | 35mm cinema lens, f/2.0 shallow depth of field, eye-level natural framing, subtle film grain, `16:9` aspect ratio. |

---

## 2. Slide-by-Slide Storyboard Table (L01)

| Asset ID / Template | Shot Type | Subject & Blocking | Exact Japanese Text (Layer 1 SSOT) | Negative Space & Composition Notes |
| :--- | :--- | :--- | :--- | :--- |
| **`L01_keyframe_clean`** (`KEYFRAME_CLEAN`) | Medium eye-level POV shot (16:9) | Japanese airport information staff standing behind the warm wood-and-stone counter at Haneda Terminal 3, looking toward the camera with a calm, welcoming posture. Folded Tokyo transit map and Suica card resting neatly on the counter; sunlit glass concourse and softly blurred Keikyu/Monorail wayfinding behind. | **NONE (ZERO text, ZERO logos, ZERO UI)** | Open sunlit architectural negative space in the **upper-left** third (reserved for downstream Cover typography and Mission card). Staff positioned slightly right-of-center on the rule-of-thirds line. |
| **Slide 1: `L01_slide1_cover`** (`SLIDE_COVER`) | Same base frame as `KEYFRAME_CLEAN` | Exact preservation of `KEYFRAME_CLEAN` subject, counter, props, and morning daylight. | Eyebrow: `TABI+ \| LESSON 01`<br>Title JA: `空港・市内移動`<br>Subtitle EN: `Airport & Getting to the City` | Editorial Casa BRUTUS / Kinfolk typography placed cleanly in the **upper-left** negative space; zero overlap with the staff's face or counter props. |
| **Slide 2: `L01_slide2_phrases`** (`SLIDE_PHRASES`) | 3-panel vertical editorial triptych (16:9) | **Left**: Traveler at Haneda counter politely gesturing to ask a direction.<br>**Center**: Traveler holding/showing a transit map & Suica card near a ticket/taxi point.<br>**Right**: Traveler pointing gently toward a Keikyu/Monorail train platform sign while checking with staff. | Pill 1: `すみません、〜はどこですか？` (*Excuse me, where is ~?*)<br>Pill 2: `〜までお願いします。` (*To ~, please.*)<br>Pill 3: `これで大丈夫ですか？` (*Is this the right one?*) | Three equal vertical frames separated by thin crisp off-white gutters; frosted translucent pills anchored at the lower third of each panel, completely clear of faces. |
| **Slide 3: `L01_slide3_roleplay`** (`SLIDE_ROLEPLAY`) | 2x2 cinematic film-still grid (16:9) | **P1 (TL)**: Over-the-shoulder shot of Traveler approaching counter with suitcase.<br>**P2 (TR)**: Medium shot of Staff smiling and gesturing straight ahead then right.<br>**P3 (BL)**: Traveler pointing to渋谷/Shibuya area on the Tokyo transit map with Suica card in hand.<br>**P4 (BR)**: Staff nodding reassuringly with two-step transfer gesture; Traveler smiling in relief. | P1: `すみません、電車の乗り場はどこですか？`<br>P2: `京急線ですか？まっすぐ行って、右です。`<br>P3: `渋谷まで行きたいんですが、これで大丈夫ですか？`<br>P4: `はい、品川で山手線に乗り換えです。` / `わかりました。ありがとうございます！` | Thin crisp off-white gutters between the 4 film stills; understated translucent editorial speech bubbles placed in upper/side open air, never covering eyes or mouths. |
| **Slide 4: `L01_slide4_challenge`** (`SLIDE_CHALLENGE`) | Direct eye-level 1st-person POV (16:9) | Japanese airport information staff looking warmly straight into the camera lens from behind the Haneda counter, ready for the learner to speak (grounded in L01 Mission 1: asking for the airport bus stop). | Card Header: `MISSION 01`<br>Visual cues ONLY: minimalist bus icon + location pin + `?` (**NO full answer sentence**) | Compact frosted-glass `MISSION 01` card in the **upper-left** negative space. Model answer (`すみません、バス乗り場はどこですか？`) is intentionally omitted from the image. |

---

## 3. Video 2-Cut Timecode Storyboard (L01 POV Challenge — 20s Seamless Sequence)

> **Critical Continuity Rules**:
> - **Cut 1 MUST start from `L01_keyframe_clean` (`KEYFRAME_CLEAN`)** — NEVER from `L01_slide1_cover`.
> - **Cut 2 MUST continue from Cut 1's exact last frame** (`ffmpeg -sseof -0.1 -i L01_cut1_raw.mp4 -frames:v 1 L01_cut1_lastframe.png`, or `video_references`).
> - **Audio Strategy (Rule #3)**: Generate with Japanese-only / silent listening beats, then strip the raw video audio track (`ffmpeg -an`) and synchronize native Japanese MP3 audio generated via Chrome AI Studio / TTS.

### Cut 1 (`L01_cut1.mp4` — `00:00` to `00:10`)

| Timecode | Visual Blocking (Camera & Actor) | Native Audio Sync Note (`-an` + MP3) |
| :--- | :--- | :--- |
| **`00:00–00:03`** | Starting cleanly from `L01_keyframe_clean` at eye-level POV behind the Haneda Terminal 3 information counter, the Japanese staff member makes warm direct eye contact, gives a polite slight nod, and offers a brief welcoming greeting. | `00:00.5–00:02.6`: Play native Japanese staff greeting MP3 (`いらっしゃいませ。どうなさいましたか？`). |
| **`00:03–00:08`** | **5-Second Silent Listening Beat (Student Turn)**: Staff remains completely silent, holding warm, attentive eye contact with natural blinking, calm breathing, and a gentle encouraging head tilt as the learner speaks. | `00:03.0–00:08.0`: **Silent window (5.0s)** — Web/Slide countdown active while learner speaks L01 Mission 1 (`すみません、バス乗り場はどこですか？`) or dialogue line 1 (`すみません、電車の乗り場はどこですか？`). |
| **`00:08–00:10`** | Staff nods naturally in recognition with a warm smile and smoothly begins raising an open right palm toward the concourse corridor, holding the poised transition gesture cleanly at `00:10.0`. | `00:08.2–00:09.6`: Brief natural reaction beat (`はい、かしこまりました。` / silent visual transition into Cut 2). |

### Cut 2 (`L01_cut2.mp4` — `00:10` to `00:20`, Last-Frame Extension)

| Timecode | Visual Blocking (Camera & Actor) | Native Audio Sync Note (`-an` + MP3) |
| :--- | :--- | :--- |
| **`00:10–00:13`** *(Cut 2 `0–3s`)* | Continuing seamlessly from Cut 1's exact final frame with zero jump cut, the staff member extends an open polite hand straight forward along the concourse, then smoothly gestures to the right while speaking clearly in Japanese. | `00:10.2–00:13.0`: Play native Japanese staff direction MP3 (`京急線ですか？まっすぐ行って、右です。` — or bus stop direction variant for Mission 1). |
| **`00:13–00:18`** *(Cut 2 `3–8s`)* | Staff briefly touches the folded Tokyo transit map beside the Suica card on the counter to indicate the transfer point, then looks back up into the camera with an attentive smile for the learner's confirmation turn. | `00:13.2–00:17.8`: Follow-up student confirmation beat (`渋谷まで行きたいんですが、これで大丈夫ですか？`) or staff confirmation MP3 (`はい、品川で山手線に乗り換えです。`). |
| **`00:18–00:20`** *(Cut 2 `8–10s`)* | Staff gives a reassuring smile and a gentle, polite Japanese bow to close the interaction naturally. | `00:18.0–00:19.8`: Warm closing beat (`お気をつけてどうぞ。` / natural ambient fade). |

### FFmpeg Assembly Reference (Rule #3 & Rule #4)

```bash
# 1. Extract Cut 1 last frame for Cut 2 generation
ffmpeg -sseof -0.1 -i L01_cut1_raw.mp4 -frames:v 1 L01_cut1_lastframe.png

# 2. Strip raw audio from both clips (zero risk of foreign-language artifacts)
ffmpeg -i L01_cut1_raw.mp4 -an -c:v copy L01_cut1_mute.mp4
ffmpeg -i L01_cut2_raw.mp4 -an -c:v copy L01_cut2_mute.mp4

# 3. Concatenate into one seamless 20s silent master video
printf "file 'L01_cut1_mute.mp4'\nfile 'L01_cut2_mute.mp4'\n" > concat_L01.txt
ffmpeg -f concat -safe 0 -i concat_L01.txt -c copy L01_pov_20s_mute.mp4
```

---

## 4. Ready-to-Run Populated Prompts (L01)

### 4.1 `KEYFRAME_CLEAN` (`L01_keyframe_clean.png`)
- **Aspect Ratio**: `16:9`
- **Image References**: None

```text
Editorial live-action photograph in the style of Casa BRUTUS and Kinfolk magazine, 16:9 widescreen composition.
Setting: Haneda Airport Terminal 3 Arrivals Concourse in Tokyo — spacious glass-walled arrival hall with clean Japanese architectural lines, a warm pale-wood and light-stone information counter in the foreground, polished pale tile floors, and distant softly out-of-focus railway concourse wayfinding for the Keikyu Line and Tokyo Monorail.
Subject: A real Japanese airport information staff member (late 20s to early 30s) standing naturally behind the information counter slightly right-of-center, wearing a neat tailored navy-blue airport uniform jacket, crisp white collared shirt, understated burgundy-slate neckerchief, and a small blank lanyard. Calm, warm, approachable expression, natural posture, looking directly toward the camera at eye level.
Props & environment details: On the clean information counter sit a neatly folded Tokyo rail transit map and a green-and-silver Suica IC transit card beside a minimal desk tray. Softly blurred travelers moving far in the background.
Lighting & color: Soft morning natural Japanese daylight streaming diagonally through floor-to-ceiling terminal windows, gentle architectural reflections, balanced natural skin tones, muted off-white, wood, and slate-navy palette.
Camera: 35mm cinema lens, f/2.0 shallow depth of field, eye-level natural framing, subtle film grain. Open, uncluttered sunlit architectural negative space in the upper-left third of the frame.
Strict constraints: Photorealistic live-action photography only, real human appearance, no anime or illustration style. ZERO text, ZERO logos, ZERO typography, ZERO UI overlays, ZERO watermarks, ZERO readable name tags anywhere in the image. Keep distant environmental signage softly blurred in natural bokeh.
```

---

### 4.2 Slide 1 — `SLIDE_COVER` (`L01_slide1_cover.png`)
- **Aspect Ratio**: `16:9`
- **Image References**: `["L01_keyframe_clean.png"]`

```text
Using the referenced KEYFRAME_CLEAN photograph as the exact base image, preserve the Japanese airport staff member, Haneda Terminal 3 information counter, Tokyo transit map, Suica card, morning lighting, and background unchanged, and add restrained Casa BRUTUS / Kinfolk editorial typography cleanly placed in the upper-left open negative space (never overlapping the staff member's face):
- Small uppercase tracking eyebrow: "TABI+ | LESSON 01"
- Clean modern Japanese sans-serif headline: "空港・市内移動"
- Subtle understated English subtitle directly below: "Airport & Getting to the City"
Use crisp high-contrast minimal typography with subtle natural readability over the sunlit architectural background (no opaque boxes, no drop-shadow stickers, no badges, no extra icons, no additional text anywhere else in the frame). Render all Japanese characters accurately verbatim.
```

---

### 4.3 Slide 2 — `SLIDE_PHRASES` (`L01_slide2_phrases.png`)
- **Aspect Ratio**: `16:9`
- **Image References**: `["L01_keyframe_clean.png"]`

```text
Create a 16:9 editorial 3-panel vertical triptych photograph maintaining exact Haneda Airport Terminal 3 location, morning natural Japanese daylight, color palette, and staff uniform continuity from the referenced KEYFRAME_CLEAN image, introducing the recurring late-20s solo traveler (white T-shirt under olive-green overshirt, compact charcoal-gray daypack, matte carry-on suitcase). Separate the 3 side-by-side photographic vignettes with thin, crisp off-white gutters:
- Left vignette: The traveler stands politely at the Haneda Terminal 3 information counter asking the navy-uniformed Japanese staff member for directions, open palm gesture, warm sunlit concourse behind them. Near the bottom, place a minimal frosted-glass translucent pill with crisp dark text: "すみません、〜はどこですか？" and subtle smaller English underneath: "Excuse me, where is ~?".
- Center vignette: Close medium shot of the traveler holding a green-and-silver Suica card and pointing to a destination on a folded Tokyo transit map at the bright terminal transit desk / taxi stand area. Near the bottom, place a matching frosted-glass translucent pill with: "〜までお願いします。" and subtle smaller English underneath: "To ~, please.".
- Right vignette: Medium shot of the traveler gesturing gently toward the Haneda Keikyu Line / Tokyo Monorail concourse direction while checking with the smiling Japanese staff member. Near the bottom, place a matching frosted-glass translucent pill with: "これで大丈夫ですか？" and subtle smaller English underneath: "Is this the right one?".
Casa BRUTUS / Kinfolk editorial photography aesthetic, 35mm cinema look, photorealistic real humans. Render every Japanese character verbatim with zero typos, zero extra titles, zero badges, and zero decorative clutter.
```

---

### 4.4 Slide 3 — `SLIDE_ROLEPLAY` (`L01_slide3_roleplay.png`)
- **Aspect Ratio**: `16:9`
- **Image References**: `["L01_keyframe_clean.png"]`

```text
Create a 16:9 2x2 grid of 4 cinematic live-action film stills separated by thin, crisp off-white gutters, preserving the exact Haneda Airport Terminal 3 arrivals concourse, morning daylight, navy-uniformed Japanese staff member, and recurring late-20s solo traveler (white T-shirt, olive-green overshirt, charcoal-gray daypack, carry-on suitcase) from the referenced KEYFRAME_CLEAN photograph. Reading left-to-right, top-to-bottom:
- Panel 1 (Top-Left): Over-the-shoulder cinematic shot of the traveler rolling a carry-on suitcase up to the Haneda information counter and addressing the Japanese staff member politely. Clean minimal editorial speech bubble away from faces: "すみません、電車の乗り場はどこですか？".
- Panel 2 (Top-Right): Eye-level medium shot of the Japanese staff member smiling calmly and gesturing straight ahead and then to the right with an open, polite hand motion. Clean minimal editorial speech bubble away from faces: "京急線ですか？まっすぐ行って、右です。".
- Panel 3 (Bottom-Left): Medium shot of the traveler holding a green-and-silver Suica card and pointing gently to the folded Tokyo transit map on the counter to confirm the route. Clean minimal editorial speech bubble away from faces: "渋谷まで行きたいんですが、これで大丈夫ですか？".
- Panel 4 (Bottom-Right): Warm two-shot across the counter as the staff member nods reassuringly while indicating a transfer, and the traveler smiles with relief and gratitude. Clean minimal editorial speech bubbles away from faces: "はい、品川で山手線に乗り換えです。" and "わかりました。ありがとうございます！".
35mm cinema lens, natural Japanese daylight, photorealistic live-action photography (never anime or comic art). Keep speech bubbles understated, sharp, and legible with every Japanese character rendered verbatim and zero extra headers or badges.
```

---

### 4.5 Slide 4 — `SLIDE_CHALLENGE` (`L01_slide4_challenge.png`)
- **Aspect Ratio**: `16:9`
- **Image References**: `["L01_keyframe_clean.png"]`

```text
Using the referenced KEYFRAME_CLEAN photograph for exact Haneda Airport Terminal 3 location, morning natural Japanese daylight, counter props (folded Tokyo transit map and Suica card), and navy-uniformed Japanese staff continuity, create a 16:9 first-person POV live-action photograph:
Subject & framing: Eye-level first-person POV looking directly across the warm wood-and-stone information counter at the Japanese airport staff member, who looks warmly and directly into the camera lens with an attentive, welcoming smile as if waiting for the viewer to speak. 35mm cinema lens, shallow depth of field.
Overlay card: In the upper-left open negative space (completely clear of the staff member's face), place a single compact, understated frosted-glass translucent card with a thin 1px white border:
- Tiny uppercase header: "MISSION 01"
- Visual cues ONLY: a clean minimalist monochrome airport shuttle bus line icon, a small location-pin icon, and a simple "?" symbol arranged cleanly in a single row.
Strict constraints: Photorealistic live-action photography. Do NOT write any full Japanese sentence, romaji, or answer text on the card or anywhere in the image. Zero extra badges, zero timers, zero cluttered graphics.
```

---

### 4.6 Video Cut 1 — `VIDEO_CUT_1` (`L01_cut1_raw.mp4`, 0–10s)
- **Aspect Ratio**: `16:9`
- **Image References**: `["L01_keyframe_clean.png"]` *(NEVER use `L01_slide1_cover.png`)*

```text
First-person POV live-action video continuing directly from the referenced KEYFRAME_CLEAN frame, 16:9 widescreen, 35mm cinema camera locked at eye level with subtle natural handheld micro-movement.
Setting & lighting: Haneda Airport Terminal 3 Arrivals Concourse bathed in soft morning natural Japanese daylight through glass walls, warm wood-and-stone information counter with a folded Tokyo transit map and green-and-silver Suica card in the foreground, softly blurred concourse signage and distant travelers in the background.
Subject: The exact same real Japanese airport information staff member from KEYFRAME_CLEAN (late 20s to early 30s, neat navy airport uniform jacket, white collared shirt, understated neckerchief, blank lanyard), photorealistic live-action footage.
Second-by-second blocking:
- 0–3s: The staff member looks up warmly into the camera lens, offers a polite slight nod, and gives a brief natural Japanese greeting with a gentle welcoming smile.
- 3–8s: Silent listening beat — the staff member remains completely silent, holding warm, attentive eye contact with natural blinking, calm breathing, and a slight encouraging head tilt while waiting for the viewer to speak.
- 8–10s: The staff member nods naturally in recognition with a warm expression and smoothly begins raising an open right palm toward the concourse corridor, holding this clean transition posture steadily through second 10 for seamless continuation.
Strict constraints: Real Japanese human, photorealistic live-action only. Speak ONLY natural Japanese during the opening greeting — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

---

### 4.7 Video Cut 2 — `VIDEO_CUT_2` (`L01_cut2_raw.mp4`, 10–20s Last-Frame Extension)
- **Aspect Ratio**: `16:9`
- **Image / Video References**: `["L01_cut1_lastframe.png"]` (or `video_references: ["L01_cut1_raw.mp4"]`)

```text
Seamless direct continuation from the exact final frame of Cut 1 (identical real Japanese airport staff member, navy uniform jacket, white collared shirt, Haneda Terminal 3 information counter, folded Tokyo transit map, Suica card, morning daylight, eye-level camera position, and shallow depth of field — zero jump cut, zero wardrobe or lighting shift), 16:9 widescreen, 35mm cinema eye-level POV.
Second-by-second blocking:
- 0–3s (timeline 10–13s): Continuing smoothly from the raised open-palm transition gesture of Cut 1, the staff member gestures straight ahead along the concourse and then smoothly to the right with polite, natural Japanese hand movement while speaking briefly in clear natural Japanese.
- 3–8s (timeline 13–18s): The staff member glances down briefly to gesture gently toward the folded Tokyo transit map next to the Suica card on the counter, then looks back up into the camera with a warm, attentive smile during a quiet listening beat for the viewer's confirmation.
- 8–10s (timeline 18–20s): The staff member gives a reassuring nod, a warm smile, and a polite slight Japanese bow to conclude the interaction naturally.
Strict constraints: Maintain 100% visual continuity with Cut 1's last frame. Real Japanese human, photorealistic live-action only. Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```
