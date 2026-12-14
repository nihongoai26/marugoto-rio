# TABI+（旅の日本語）Layer 1.5 — L02–L08 Storyboards & Ready-to-Run Prompts

> **Traceability**:
> - **Layer 0**: `docs/tabi_plus/L0_CURRICULUM.md` (`L02`–`L08`)
> - **Layer 1 SSOT**: `docs/tabi_plus/L1_SCRIPTS_L01_L08.md` (All Japanese phrases and dialogues below are verbatim True-A1 from Layer 1, Rule #15)
> - **Templates**: `docs/tabi_plus/PROMPT_TEMPLATES.md` (Templates A–F; Slides 1–4 instantiate Templates B–E from each lesson's `KEYFRAME_CLEAN`)
> - **Governance**: `docs/PRODUCTION_RULES.md` (Rules #1–#16)

## Shared Global Continuity & Assembly Reference (L02–L08)

- **Recurring Traveler (Character B, Slides 2–3)**: Late-20s solo traveler wearing a clean white T-shirt under an olive-green overshirt and carrying a compact charcoal-gray daypack.
- **Camera & Aesthetic Lock**: Casa BRUTUS / Kinfolk editorial live-action photography, photorealistic real Japanese humans, `16:9` widescreen, 35mm cinema lens (`f/2.0` shallow depth of field, eye-level natural framing, subtle film grain).
- **Non-Negotiable Video & Audio Rules**:
  1. `VIDEO_CUT_1` (`00:00–00:10`) **MUST** start from ④ 1m Bust-Up POV Poster + ② 6-Frame 20s Storyboard (`["tabi_l0x_pov_poster.jpg", "TABI_Plus_L0X_Storyboard_20s.jpg"]` / `[POV_POSTER_1M, STORYBOARD_6FRAME_20S]`) — NEVER feed 35mm wide `Lxx_keyframe_clean.png` (`KEYFRAME_CLEAN`), `SLIDE_COVER`, or any image with text/UI into Veo 3.1.
  2. `VIDEO_CUT_2` (`00:10–00:20`) **MUST** continue directly from Cut 1's exact last frame (`Lxx_cut1_lastframe.png` or `video_references`).
  3. **Native Lip-Synced Video Audio + Venue Room Tone Mandatory (`ffmpeg -an` + Separate TTS Dubbing STRICTLY FORBIDDEN — Rule #3 & Rule #16)**: Video prompts must enforce exact scripted Japanese speech during speaking beats and strict vocal silence + natural venue ambient room tone during listening beats (zero English speech, zero gibberish, zero on-screen text/subtitles/UI, zero personal names anywhere). **NEVER strip video audio (`ffmpeg -an`) or dub separate TTS MP3s over on-camera POV speakers** — verify the generated audio stream and preserve the native AAC audio track (`-c:a aac -b:a 96k -ac 1 -af "loudnorm=I=-16:TP=-1.5:LRA=11"`). Use TTS MP3 strictly for off-camera learner model answers and static text rows.
  4. **True Zero-Beginner A1 & Dual-Edition Slides (Rule #15)**: All L02–L08 phrases and dialogues strictly follow the ultra-short True-A1 lines in `docs/tabi_plus/L1_SCRIPTS_L01_L08.md` (zero N4/A2 verb conjugations in L02–L04), and every static slide (Slides 1–4) is generated in both **Variant R (Romaji primary + small hiragana)** and **Variant J (Kana/Kanji)** from `KEYFRAME_CLEAN`.
  5. **Unbroken Direct Camera Eye Contact & 1m Bust-Up Distance (Rule #16 — TOP PRIORITY)**: In `KEYFRAME_CLEAN` and all POV videos (`VIDEO_CUT_1` / `VIDEO_CUT_2`), the Japanese interlocutor **MUST** maintain unbroken direct eye contact straight into the camera lens for the entire shot (during greeting, during the silent listening beat, and during the nod/response/gesture) — never looking sideways, away from the camera, or at other staff. Wide `KEYFRAME_CLEAN` is reserved for cover slides; POV videos and challenge cuts **MUST** be framed close at **chest-up bust-up (`medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level`)** — never a distant wide shot.

```bash
# Reusable FFmpeg Web Optimization & Assembly Pattern (replace L0X / l0x with L02..L08 / l02..l08 — NEVER use -an!)
# MANDATORY 2-cut (~16-22s) 2-turn seamless assembly (10s 1-turn shortcuts forbidden!)
ffmpeg -sseof -0.1 -i L0X_cut1_raw.mp4 -frames:v 1 L0X_cut1_lastframe.png
ffmpeg -y -i L0X_cut1_raw.mp4 -vf "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2" -c:v libx264 -pix_fmt yuv420p -crf 26 -c:a aac -b:a 96k -ac 1 -af "loudnorm=I=-16:TP=-1.5:LRA=11" L0X_cut1_norm.mp4
ffmpeg -y -i L0X_cut2_raw.mp4 -vf "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2" -c:v libx264 -pix_fmt yuv420p -crf 26 -c:a aac -b:a 96k -ac 1 -af "loudnorm=I=-16:TP=-1.5:LRA=11" L0X_cut2_norm.mp4
printf "file 'L0X_cut1_norm.mp4'\nfile 'L0X_cut2_norm.mp4'\n" > concat_L0X.txt
ffmpeg -y -f concat -safe 0 -i concat_L0X.txt -c copy -movflags +faststart assets/video/tabi_l0x_pov.mp4
```

---

## L02: ホテル（チェックイン＆荷物預け）

### 1. Visual Bible (L02 Continuity Lock)

| Dimension | Locked L02 Specification |
| :--- | :--- |
| **Location** | Warm, minimalist boutique hotel reception lobby in Shibuya or Kyoto — vertical natural-wood louver wall behind a solid pale-oak reception desk, soft plaster walls, potted indoor olive branch in a ceramic vessel. |
| **Lighting & Palette** | Warm late-afternoon Japanese daylight filtering through sheer lobby curtains combined with soft recessed architectural cove lighting. Warm oak, cream plaster, matte charcoal, and soft linen neutrals. |
| **Character A (Hotel Staff)** | Late-20s to early-30s Japanese hotel front desk staff member standing behind the oak counter. Warm, composed smile, crisp tailored charcoal-gray minimalist blazer over a clean white stand-collar shirt, zero name tag. |
| **Character B (Recurring Traveler)** | Late-20s solo traveler (Slides 2–3): clean white T-shirt under an olive-green overshirt, compact charcoal-gray daypack, matte carry-on suitcase. |
| **Key Props** | Minimalist matte wooden/slate room key card (`502` sleeve kept blank/unreadable in `KEYFRAME_CLEAN`), dark leather check-in tray, sleek passport cover, matte carry-on suitcase beside the counter. |
| **Camera & Optics** | 35mm cinema lens, `f/2.0` shallow depth of field, eye-level natural framing, subtle film grain, `16:9`. |

### 2. Slide Storyboard Table (L02)

| Asset ID / Template | Shot Type | Subject & Blocking | Exact Japanese Text (Layer 1 SSOT) | Negative Space & Composition |
| :--- | :--- | :--- | :--- | :--- |
| **`L02_keyframe_clean`** (`KEYFRAME_CLEAN`) | Medium eye-level POV (16:9) | Japanese hotel front desk staff standing behind the pale-oak reception counter slightly right-of-center, looking warmly into the lens; dark leather check-in tray and blank wooden key card resting neatly on the desk against the backlit wood louver wall. | **NONE (ZERO text, ZERO logos, ZERO UI)** | Open sunlit/warm architectural wood-louver negative space in the **upper-left** third. |
| **Slide 1: `L02_slide1_cover`** (`SLIDE_COVER`) | Base: `KEYFRAME_CLEAN` | Exact preservation of `KEYFRAME_CLEAN` staff, oak reception counter, lighting, and lobby background. | Eyebrow: `TABI+ \| LESSON 02`<br>Title JA: `ホテル`<br>Subtitle EN: `Hotel Check-In & Luggage` | Minimal Casa BRUTUS / Kinfolk typography in **upper-left** negative space. |
| **Slide 2: `L02_slide2_phrases`** (`SLIDE_PHRASES`) | 3-panel vertical triptych (16:9) | **L**: Traveler arriving at oak reception desk with passport in hand.<br>**C**: Traveler resting a hand on a matte carry-on suitcase beside the desk, asking staff.<br>**R**: Traveler gesturing lightly at a small lobby info card/phone while staff points gently toward the desk card. | Pill 1: `チェックイン、おねがいします。` (*Check-in, please.*)<br>Pill 2: `にもつ、いいですか？` (*Can I leave my luggage?*)<br>Pill 3: `Wi-Fiは どこですか？` (*Where is the Wi-Fi?*) | Crisp thin off-white gutters; frosted translucent pills anchored at lower third of each panel. |
| **Slide 3: `L02_slide3_roleplay`** (`SLIDE_ROLEPLAY`) | 2x2 film-still grid (16:9) | **P1 (TL)**: Over-the-shoulder of Traveler approaching oak counter with suitcase.<br>**P2 (TR)**: Staff offering polite open-hand gesture toward check-in tray; Traveler handing over passport.<br>**P3 (BL)**: Staff presenting room key card with both hands across the counter.<br>**P4 (BR)**: Traveler gesturing to suitcase by the counter; Staff smiling reassuringly and stepping to receive it. | P1: `すみません。チェックイン、おねがいします。`<br>P2: `はい。パスポート、おねがいします。` / `パスポート、どうぞ。`<br>P3: `ありがとうございます。502です。`<br>P4: `にもつ、いいですか？` / `はい、だいじょうぶです！` | Thin off-white gutters; understated editorial speech bubbles placed away from faces. |
| **Slide 4: `L02_slide4_challenge`** (`SLIDE_CHALLENGE`) | Direct 1st-person POV (16:9) | Hotel front desk staff looking warmly into the camera behind the oak counter, waiting for the learner to speak (grounded in L02 Mission 1: check-in). | Card Header: `MISSION 02`<br>Visual cues ONLY: minimalist key-card icon + outward arrow + hotel bell icon (**NO full answer sentence**) | Compact frosted-glass card in **upper-left** negative space; model answer (`チェックイン、おねがいします。`) omitted. |

### 3. 20-Second 2-Cut POV Video Timecode (L02)

| Cut & Timecode | Visual Blocking (Camera & Actor) | Native Lip-Synced Video Audio & Room Tone (AAC Preserved) |
| :--- | :--- | :--- |
| **Cut 1** `00:00–00:03` | Starting from `tabi_l02_pov_poster.jpg` + `TABI_Plus_L02_Storyboard_20s.jpg` at eye-level POV across the pale-oak counter, the Japanese hotel staff member smiles warmly, offers a polite slight bow, and greets the viewer. | `00:00.5–00:02.4`: Native lip-synced staff greeting (`いらっしゃいませ。こんにちは。`). |
| **Cut 1** `00:03–00:08` | **5s Silent Student Beat**: Staff remains silent with warm, attentive eye contact, natural blinking, and a poised posture waiting for the learner to speak. | `00:03.0–00:08.0`: **Silent window (5.0s)** — learner speaks Mission 1 (`チェックイン、おねがいします。`) or (`すみません。チェックイン、おねがいします。`). |
| **Cut 1** `00:08–00:10` | Staff nods warmly in recognition and smoothly opens both hands toward the leather check-in tray on the counter, holding the poised transition gesture at `00:10.0`. | `00:08.2–00:09.8`: Brief acknowledgement (`はい。`). |
| **Cut 2** `00:10–00:13` *(0–3s)* | Seamless last-frame continuation with zero jump cut: staff gently gestures toward the leather tray to receive the passport/key card while speaking calmly in Japanese. | `00:10.2–00:12.8`: Native lip-synced staff follow-up (`はい。パスポート、おねがいします。` or `ありがとうございます。502です。`). |
| **Cut 2** `00:13–00:18` *(3–8s)* | Staff smoothly presents a clean key card/tray gesture while keeping unbroken direct camera-lens eye contact, then holds a warm, attentive listening beat for the learner's luggage request (`にもつ、いいですか？`). | `00:13.2–00:17.8`: Student luggage turn (`にもつ、いいですか？`) + staff response (`はい、だいじょうぶです！`). |
| **Cut 2** `00:18–00:20` *(8–10s)* | Staff gives a reassuring smile and a polite Japanese bow to close the interaction naturally. | `00:18.0–00:19.8`: Polite closing beat (`ありがとうございます。` / ambient fade). |

### 4. Ready-to-Run Prompts (L02)

#### `KEYFRAME_CLEAN` (`L02_keyframe_clean.png` | `16:9` | Image Refs: None)
```text
Editorial live-action photograph in the style of Casa BRUTUS and Kinfolk magazine, 16:9 widescreen composition.
Setting: A calm, minimalist boutique hotel reception lobby in Tokyo or Kyoto featuring a warm vertical pale-wood louver backdrop wall, soft off-white plaster surfaces, a solid pale-oak reception desk in the foreground, and a ceramic vessel with an olive branch softly out of focus in the background.
Subject: A real Japanese hotel front desk staff member (late 20s to early 30s) standing naturally behind the oak reception counter slightly right-of-center, wearing a neat tailored charcoal-gray blazer over a crisp white stand-collar shirt with no name badge. Calm, warm, welcoming smile, natural posture, maintaining unbroken direct eye contact straight into the camera lens at eye level.
Props & environment details: On the clean oak counter sit a minimalist dark leather check-in tray and a blank matte wooden room key card sleeve beside a subtle ceramic pen rest.
Lighting & color: Soft late-afternoon natural Japanese daylight filtering through sheer lobby curtains blended with warm indirect architectural cove lighting, balanced natural skin tones, muted oak, cream, and charcoal neutrals.
Camera: 35mm cinema lens, f/2.0 shallow depth of field, eye-level natural framing, subtle film grain. Clean open architectural negative space in the upper-left third of the frame.
Strict constraints: Photorealistic live-action photography only, real human appearance, no anime or illustration style. Mandatory Rule #16 eye contact: subject MUST maintain unbroken direct eye contact straight into the camera lens (NO sideways glance, NO looking away from the camera, NO looking at off-screen staff). ZERO text, ZERO logos, ZERO typography, ZERO UI overlays, ZERO watermarks, ZERO readable numbers or name tags anywhere in the image.
```

#### `VIDEO_CUT_1` (`L02_cut1_raw.mp4` | `0–10s` | Image Refs: `["tabi_l02_pov_poster.jpg", "TABI_Plus_L02_Storyboard_20s.jpg"]` — `[POV_POSTER_1M, STORYBOARD_6FRAME_20S]`)
```text
First-person POV live-action video continuing from the referenced 1m bust-up POV poster (tabi_l02_pov_poster.jpg) and 6-frame 20s storyboard (TABI_Plus_L02_Storyboard_20s.jpg) (framed tight at chest-up bust-up: medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level — never a distant wide shot), 16:9 widescreen, subtle natural handheld micro-movement.
Setting & lighting: Minimalist Japanese boutique hotel reception lobby with warm pale-wood louver backdrop, solid oak front desk with dark leather check-in tray and blank wooden key card, soft natural daylight and warm architectural cove lighting.
Subject: The exact same real Japanese hotel front desk staff member from tabi_l02_pov_poster.jpg (late 20s to early 30s, tailored charcoal blazer, white stand-collar shirt, no name tag), photorealistic live-action footage, maintaining unbroken direct eye contact straight into the camera lens for the entire shot.
Second-by-second blocking:
- 0–3s: The staff member makes warm direct eye contact with the camera, gives a polite slight bow, and speaks a brief welcoming Japanese hotel greeting with a gentle smile.
- 3–8s: Silent listening beat — the staff member remains completely silent, holding warm, attentive eye contact with natural blinking, calm breathing, and a slight encouraging nod while waiting for the viewer to speak.
- 8–10s: The staff member nods warmly in recognition and smoothly opens both hands politely toward the dark leather tray on the oak counter, holding this clean transition posture steadily through second 10.
Strict constraints: Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during greeting, during the 3–8s silent listening beat, and during the nod/response/gesture) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

#### `VIDEO_CUT_2` (`L02_cut2_raw.mp4` | `10–20s` | Refs: `["L02_cut1_lastframe.png"]` or `video_references: ["L02_cut1_raw.mp4"]`)
```text
Seamless direct continuation from the exact final frame of Cut 1 (identical real Japanese hotel front desk staff member, charcoal blazer, white stand-collar shirt, pale-oak reception desk, wood louver backdrop, warm lobby lighting, eye-level camera angle, and shallow depth of field — zero jump cut, zero wardrobe or lighting shift), 16:9 widescreen, medium close-up (bust-up), 50mm lens, 1m face-to-face conversational distance, centered eye-level POV.
Second-by-second blocking:
- 0–3s (timeline 10–13s): Continuing smoothly from the open-hand gesture toward the leather tray, the staff member gestures politely to receive a passport/key card while speaking briefly in calm, natural Japanese.
- 3–8s (timeline 13–18s): Keeping unbroken direct eye contact straight into the camera lens, the staff member gently slides the blank wooden key card forward on the counter and holds a warm, reassuring smile during a quiet listening beat for the viewer's follow-up request.
- 8–10s (timeline 18–20s): The staff member nods graciously and offers a polite, unhurried Japanese bow with a warm smile to conclude the interaction naturally.
Strict constraints: Maintain 100% visual continuity with Cut 1's last frame. Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during speaking, during the silent listening beat, and during the nod/response) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

---

## L03: コンビニ（毎日の小さな会計）

### 1. Visual Bible (L03 Continuity Lock)

| Dimension | Locked L03 Specification |
| :--- | :--- |
| **Location** | Clean, modern Tokyo neighborhood convenience store (konbini) checkout counter in the early evening — warm minimalist wooden/white laminate counter, softly blurred neatly stocked snack and drink shelves in the background, subtle warm glass storefront glow. |
| **Lighting & Palette** | Clean, soft evening interior store lighting balanced with warm golden-hour/dusk light near the storefront glass (editorial Casa BRUTUS grading — never harsh fluorescent green). Crisp off-whites, warm wood, muted navy, and natural skin tones. |
| **Character A (Konbini Clerk)** | Early-to-mid-20s Japanese convenience store clerk standing behind the register counter. Friendly, helpful expression, neat navy-and-white striped/solid store apron over a clean white short-sleeve collared shirt, zero readable name badge or brand logo. |
| **Character B (Recurring Traveler)** | Late-20s solo traveler (Slides 2–3): clean white T-shirt under an olive-green overshirt, compact charcoal-gray daypack. |
| **Key Props** | Neatly wrapped Japanese bento box and triangular onigiri resting on the counter, contactless IC card reader pad (blank screen, no logos), green-and-silver Suica card in Traveler's hand (Slides 2–3). |
| **Camera & Optics** | 35mm cinema lens, `f/2.0` shallow depth of field, eye-level natural framing, subtle film grain, `16:9`. |

### 2. Slide Storyboard Table (L03)

| Asset ID / Template | Shot Type | Subject & Blocking | Exact Japanese Text (Layer 1 SSOT) | Negative Space & Composition |
| :--- | :--- | :--- | :--- | :--- |
| **`L03_keyframe_clean`** (`KEYFRAME_CLEAN`) | Medium eye-level POV (16:9) | Friendly Japanese konbini clerk behind the clean checkout counter slightly right-of-center, looking directly into the lens; wrapped bento box, onigiri, and blank contactless IC card reader pad on the counter; softly blurred store shelves behind. | **NONE (ZERO text, ZERO logos, ZERO UI)** | Uncluttered soft-focus store upper aisle negative space in the **upper-left** third. |
| **Slide 1: `L03_slide1_cover`** (`SLIDE_COVER`) | Base: `KEYFRAME_CLEAN` | Exact preservation of `KEYFRAME_CLEAN` clerk, counter, bento/onigiri props, IC reader, and lighting. | Eyebrow: `TABI+ \| LESSON 03`<br>Title JA: `コンビニ`<br>Subtitle EN: `Everyday Convenience Store Checkout` | Minimal editorial typography in **upper-left** negative space; zero overlap with clerk's face. |
| **Slide 2: `L03_slide2_phrases`** (`SLIDE_PHRASES`) | 3-panel vertical triptych (16:9) | **L**: Traveler smiling politely with a light open-hand wave while patting their charcoal daypack to decline a bag.<br>**C**: Traveler holding a Suica card just above the counter's contactless IC reader pad.<br>**R**: Traveler gently pointing to a wrapped bento box on the counter while asking the clerk to heat it. | Pill 1: `ふくろは だいじょうぶです。` (*No bag, thanks.*)<br>Pill 2: `あたため、おねがいします。` (*Warm it up, please.*)<br>Pill 3: `カードで おねがいします。` (*By card, please.*) | Crisp off-white gutters; frosted translucent pills anchored at lower third of each panel. |
| **Slide 3: `L03_slide3_roleplay`** (`SLIDE_ROLEPLAY`) | 2x2 film-still grid (16:9) | **P1 (TL)**: Clerk gently holding the bento box with an attentive smile, asking if it should be heated; Traveler nodding.<br>**P2 (TR)**: Clerk gesturing toward the bag area; Traveler lightly waving a hand with a friendly smile.<br>**P3 (BL)**: Clerk gesturing calmly toward the counter total/reader.<br>**P4 (BR)**: Traveler tapping a green-and-silver Suica card on the IC card reader as the clerk smiles warmly. | P1: `いらっしゃいませ。あたためますか？` / `はい、あたため、おねがいします。`<br>P2: `ふくろは いりますか？` / `ふくろは だいじょうぶです。`<br>P3: `780えんです。`<br>P4: `カードで おねがいします。` | Thin off-white gutters; understated editorial speech bubbles placed away from faces. |
| **Slide 4: `L03_slide4_challenge`** (`SLIDE_CHALLENGE`) | Direct 1st-person POV (16:9) | Konbini clerk looking warmly straight into the camera behind the counter, waiting for the learner's response (grounded in L03 Mission 1: politely declining a shopping bag). | Card Header: `MISSION 03`<br>Visual cues ONLY: minimalist shopping-bag icon with a subtle diagonal slash + backpack icon (**NO full answer sentence**) | Compact frosted-glass card in **upper-left** negative space; model answer (`ふくろは だいじょうぶです。`) omitted. |

### 3. 20-Second 2-Cut POV Video Timecode (L03)

| Cut & Timecode | Visual Blocking (Camera & Actor) | Native Lip-Synced Video Audio & Room Tone (AAC Preserved) |
| :--- | :--- | :--- |
| **Cut 1** `00:00–00:03` | Starting from `tabi_l03_pov_poster.jpg` + `TABI_Plus_L03_Storyboard_20s.jpg` framed tight at 1m bust-up eye-level POV across the checkout counter, the Japanese clerk maintains unbroken direct eye contact straight into the camera lens, gestures lightly toward the bento box without looking away, and asks in short True-A1 Japanese. | `00:00.4–00:02.8`: Native lip-synced clerk speech (`いらっしゃいませ。あたためますか？` or `ふくろは いりますか？`). |
| **Cut 1** `00:03–00:08` | **5s Silent Student Beat**: Clerk remains silent, holding friendly eye contact with natural blinking and a subtle attentive tilt of the head while waiting for the learner to reply. | `00:03.0–00:08.0`: **Silent window (5.0s)** — learner speaks (`はい、あたため、おねがいします。` or Mission 1 `ふくろは だいじょうぶです。`). |
| **Cut 1** `00:08–00:10` | Clerk nods briskly and cheerfully in confirmation and gently touches the edge of the contactless IC card reader pad on the counter, holding the clean gesture through `00:10.0`. | `00:08.2–00:09.6`: Brief confirmation (`はい！`). |
| **Cut 2** `00:10–00:13` *(0–3s)* | Seamless last-frame continuation with zero jump cut: clerk looks back up warmly and states the total while gesturing lightly toward the IC card reader pad. | `00:10.2–00:12.8`: Native lip-synced clerk total (`780えんです。`). |
| **Cut 2** `00:13–00:18` *(3–8s)* | Clerk holds unbroken direct camera-lens eye contact during an attentive listening beat for the learner's payment method (`カードで おねがいします。` / `Suicaで おねがいします。`), then nods warmly. | `00:13.0–00:17.8`: Student payment turn (Mission 2 `カードで おねがいします。` / `Suicaで おねがいします。`). |
| **Cut 2** `00:18–00:20` *(8–10s)* | Clerk offers a cheerful smile and a neat polite Japanese bow to close the transaction. | `00:18.0–00:19.8`: Native lip-synced closing (`ありがとうございました！`). |

### 4. Ready-to-Run Prompts (L03)

#### `KEYFRAME_CLEAN` (`L03_keyframe_clean.png` | `16:9` | Image Refs: None)
```text
Editorial live-action photograph in the style of Casa BRUTUS and Kinfolk magazine, 16:9 widescreen composition.
Setting: A clean, bright Tokyo neighborhood convenience store checkout counter at early evening — minimalist light-wood and off-white counter surface in the foreground, neatly stocked store shelves and glass entrance softly blurred in natural bokeh behind.
Subject: A real Japanese convenience store clerk (early to mid 20s) standing naturally behind the counter slightly right-of-center, wearing a neat plain navy-blue apron over a crisp white short-sleeve collared shirt with zero logos and zero name badge. Warm, approachable smile, attentive posture, maintaining unbroken direct eye contact straight into the camera lens at eye level.
Props & environment details: On the clean checkout counter rest a neatly wrapped Japanese bento box, a plain triangular wrapped onigiri, and a sleek matte-black contactless IC card reader pad with a blank dark screen.
Lighting & color: Soft balanced warm-neutral interior lighting blended with gentle early-evening natural daylight from the storefront glass, authentic natural skin tones, crisp off-white, warm wood, and navy tones (no harsh green fluorescent cast).
Camera: 35mm cinema lens, f/2.0 shallow depth of field, eye-level natural framing, subtle film grain. Clean, uncluttered soft-focus negative space in the upper-left third of the frame.
Strict constraints: Photorealistic live-action photography only, real human appearance, no anime or illustration style. Mandatory Rule #16 eye contact: subject MUST maintain unbroken direct eye contact straight into the camera lens (NO sideways glance, NO looking away from the camera, NO looking at off-screen staff). ZERO text, ZERO brand logos, ZERO price tags, ZERO typography, ZERO UI overlays, ZERO watermarks, ZERO readable labels anywhere in the image.
```

#### `VIDEO_CUT_1` (`L03_cut1_raw.mp4` | `0–10s` | Image Refs: `["tabi_l03_pov_poster.jpg", "TABI_Plus_L03_Storyboard_20s.jpg"]` — `[POV_POSTER_1M, STORYBOARD_6FRAME_20S]`)
```text
First-person POV live-action video continuing from the referenced 1m bust-up POV poster (tabi_l03_pov_poster.jpg) and 6-frame 20s storyboard (TABI_Plus_L03_Storyboard_20s.jpg) (framed tight at chest-up bust-up: medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level — never a distant wide shot), 16:9 widescreen, subtle natural handheld micro-movement.
Setting & lighting: Clean Tokyo convenience store checkout counter at early evening, wrapped bento box, onigiri, and blank matte-black IC card reader pad on the counter, soft warm-neutral lighting with blurred shelves behind.
Subject: The exact same real Japanese convenience store clerk from tabi_l03_pov_poster.jpg (early to mid 20s, plain navy apron over crisp white collared shirt, zero logos, zero name badge), photorealistic live-action footage, maintaining unbroken direct eye contact straight into the camera lens for the entire shot.
Second-by-second blocking:
- 0–3s: The clerk smiles warmly at the camera, maintains unbroken direct eye contact straight into the camera lens while gesturing lightly toward the wrapped bento box on the counter without looking away, and asks a brief polite question in natural Japanese.
- 3–8s: Silent listening beat — the clerk remains completely silent, holding friendly, attentive eye contact with natural blinking and a gentle encouraging posture while waiting for the viewer to respond.
- 8–10s: The clerk nods cheerfully in understanding and smoothly lowers an open right hand to indicate the contactless IC card reader pad on the counter, holding this poised transition gesture steadily through second 10.
Strict constraints: Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during greeting, during the 3–8s silent listening beat, and during the nod/response/gesture) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

#### `VIDEO_CUT_2` (`L03_cut2_raw.mp4` | `10–20s` | Refs: `["L03_cut1_lastframe.png"]` or `video_references: ["L03_cut1_raw.mp4"]`)
```text
Seamless direct continuation from the exact final frame of Cut 1 (identical real Japanese convenience store clerk, plain navy apron, white shirt, checkout counter, bento box, onigiri, matte-black IC card reader, lighting, eye-level camera angle, and shallow depth of field — zero jump cut, zero wardrobe or lighting shift), 16:9 widescreen, medium close-up (bust-up), 50mm lens, 1m face-to-face conversational distance, centered eye-level POV.
Second-by-second blocking:
- 0–3s (timeline 10–13s): Continuing smoothly from the gesture toward the contactless IC card reader pad, the clerk keeps unbroken direct eye contact straight into the camera lens and speaks briefly in natural Japanese to state the total.
- 3–8s (timeline 13–18s): The clerk holds an attentive, friendly silent listening beat while waiting for the viewer to state their payment method, then gives a quick confirming nod toward the card reader.
- 8–10s (timeline 18–20s): The clerk smiles brightly and offers a neat, polite Japanese bow to conclude the checkout naturally.
Strict constraints: Maintain 100% visual continuity with Cut 1's last frame. Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during speaking, during the silent listening beat, and during the nod/response) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

---

## L04: カフェ（カスタマイズ注文）

### 1. Visual Bible (L04 Continuity Lock)

| Dimension | Locked L04 Specification |
| :--- | :--- |
| **Location** | Sunlit specialty coffee shop counter in Kyoto — handcrafted pale-wood bar counter, matte ceramic espresso cups and pour-over drippers, small wooden pastry display case with baked goods, soft plaster wall and sunlit timber window in the background. |
| **Lighting & Palette** | Crisp, airy morning natural Japanese daylight streaming diagonally across the wooden bar counter. Casa BRUTUS / Kinfolk editorial palette: warm timber, unbleached linen, matte stoneware, charcoal canvas, rich espresso brown. |
| **Character A (Barista)** | Late-20s Japanese specialty coffee barista standing behind the wooden espresso bar. Relaxed, warm smile, dark charcoal canvas apron over a clean off-white cotton long-sleeve shirt with sleeves neatly rolled to the forearms, zero logos or name tags. |
| **Character B (Recurring Traveler)** | Late-20s solo traveler (Slides 2–3): clean white T-shirt under an olive-green overshirt, compact charcoal-gray daypack. |
| **Key Props** | Matte ceramic pour-over dripper and glass server, tall clear iced-latte glass and minimalist ceramic hot mug, wooden pastry display case, compact matte card terminal on the counter (blank screen). |
| **Camera & Optics** | 35mm cinema lens, `f/2.0` shallow depth of field, eye-level natural framing, subtle film grain, `16:9`. |

### 2. Slide Storyboard Table (L04)

| Asset ID / Template | Shot Type | Subject & Blocking | Exact Japanese Text (Layer 1 SSOT) | Negative Space & Composition |
| :--- | :--- | :--- | :--- | :--- |
| **`L04_keyframe_clean`** (`KEYFRAME_CLEAN`) | Medium eye-level POV (16:9) | Japanese barista in a dark charcoal canvas apron standing behind the sunlit Kyoto specialty coffee bar slightly right-of-center, looking warmly into the lens; pour-over dripper, ceramic cups, and wooden pastry case on the counter. | **NONE (ZERO text, ZERO logos, ZERO UI)** | Open sunlit pale-plaster wall negative space in the **upper-left** third. |
| **Slide 1: `L04_slide1_cover`** (`SLIDE_COVER`) | Base: `KEYFRAME_CLEAN` | Exact preservation of `KEYFRAME_CLEAN` barista, espresso bar, pour-over gear, pastry case, and morning light. | Eyebrow: `TABI+ \| LESSON 04`<br>Title JA: `カフェ`<br>Subtitle EN: `Ordering & Customizing at a Cafe` | Restrained editorial typography in **upper-left** negative space; zero overlap with barista's face. |
| **Slide 2: `L04_slide2_phrases`** (`SLIDE_PHRASES`) | 3-panel vertical triptych (16:9) | **L**: Close medium shot of ceramic hot cup and clear iced-latte glass on the sunlit bar as Traveler orders.<br>**C**: Traveler gesturing gently toward a sunlit window seat inside the Kyoto cafe while speaking with the barista.<br>**R**: Traveler gesturing lightly at a milk pitcher on the bar while asking the smiling barista about customization. | Pill 1: `アイスコーヒー、ひとつ おねがいします。` (*One iced coffee, please.*)<br>Pill 2: `ここで。 / もちかえりで。` (*For here. / To go.*)<br>Pill 3: `Mサイズで おねがいします。` (*Medium size, please.*) | Crisp thin off-white gutters; frosted translucent pills anchored at lower third of each panel. |
| **Slide 3: `L04_slide3_roleplay`** (`SLIDE_ROLEPLAY`) | 2x2 film-still grid (16:9) | **P1 (TL)**: Barista welcoming Traveler across the wooden counter; Traveler ordering with a friendly expression.<br>**P2 (TR)**: Barista gesturing politely toward the cafe seating area; Traveler nodding toward the interior.<br>**P3 (BL)**: Barista nodding warmly and lightly indicating the compact card terminal on the bar.<br>**P4 (BR)**: Traveler holding a contactless credit card over the counter terminal while the barista smiles. | P1: `こんにちは。どうぞ！` / `アイスコーヒー、ひとつ おねがいします。`<br>P2: `サイズは？` / `Mサイズで おねがいします。`<br>P3: `ここですか？ もちかえりですか？`<br>P4: `ここで。` | Thin off-white gutters; understated editorial speech bubbles away from faces. |
| **Slide 4: `L04_slide4_challenge`** (`SLIDE_CHALLENGE`) | Direct 1st-person POV (16:9) | Barista looking warmly straight into the camera behind the wooden coffee counter, waiting for the learner's order (grounded in L04 Mission 1: one iced coffee). | Card Header: `MISSION 04`<br>Visual cues ONLY: minimalist steaming takeaway cup icon + walking/exit arrow (**NO full answer sentence**) | Compact frosted-glass card in **upper-left** negative space; model answer (`アイスコーヒー、ひとつ おねがいします。`) omitted. |

### 3. 20-Second 2-Cut POV Video Timecode (L04)

| Cut & Timecode | Visual Blocking (Camera & Actor) | Native Lip-Synced Video Audio & Room Tone (AAC Preserved) |
| :--- | :--- | :--- |
| **Cut 1** `00:00–00:03` | Starting from `tabi_l04_pov_poster.jpg` + `TABI_Plus_L04_Storyboard_20s.jpg` at eye-level POV across the sunlit Kyoto coffee bar, the barista looks up warmly with a relaxed smile and invites the viewer's order. | `00:00.5–00:02.4`: Native lip-synced barista greeting (`こんにちは。どうぞ！`). |
| **Cut 1** `00:03–00:08` | **5s Silent Student Beat**: Barista remains silent, holding warm, attentive eye contact with natural blinking and a slight receptive nod while waiting for the learner to order. | `00:03.0–00:08.0`: **Silent window (5.0s)** — learner speaks Mission 1 (`アイスコーヒー、ひとつ おねがいします。`). |
| **Cut 1** `00:08–00:10` | Barista nods warmly in understanding and smoothly begins an open-palm gesture toward the sunlit cafe seating area, holding the transition pose cleanly at `00:10.0`. | `00:08.2–00:09.6`: Natural reaction beat (`はい！`). |
| **Cut 2** `00:10–00:13` *(0–3s)* | Seamless last-frame continuation with zero jump cut: barista completes the polite gesture toward the seating area and asks whether the drink is for here. | `00:10.2–00:12.6`: Native lip-synced barista speech (`ここですか？ もちかえりですか？`). |
| **Cut 2** `00:13–00:18` *(3–8s)* | Barista keeps unbroken direct camera-lens eye contact while listening attentively for the learner's response (`ここで。` / Mission 2 `もちかえりで。`), then nods warmly. | `00:13.0–00:17.8`: Student for-here/to-go turn (`ここで。` / Mission 2 `もちかえりで。`) + barista nod (`はい、ありがとうございます！`). |
| **Cut 2** `00:18–00:20` *(8–10s)* | Barista smiles warmly and offers a gentle nod as they turn slightly toward the ceramic cups to begin preparing the drink. | `00:18.0–00:19.8`: Warm closing beat (`ありがとうございます！`). |

### 4. Ready-to-Run Prompts (L04)

#### `KEYFRAME_CLEAN` (`L04_keyframe_clean.png` | `16:9` | Image Refs: None)
```text
Editorial live-action photograph in the style of Casa BRUTUS and Kinfolk magazine, 16:9 widescreen composition.
Setting: A tranquil, sunlit specialty coffee shop in Kyoto during late morning — handcrafted pale-wood bar counter in the foreground, minimalist plaster walls, subtle timber-framed windows, and a quiet seating area softly blurred in the background.
Subject: A real Japanese coffee barista (late 20s) standing naturally behind the wooden counter slightly right-of-center, wearing a dark charcoal canvas apron over a clean off-white cotton long-sleeve shirt with sleeves neatly rolled up, zero logos and zero name badge. Relaxed, warm smile, calm posture, maintaining unbroken direct eye contact straight into the camera lens at eye level.
Props & environment details: On the wooden bar sit a matte ceramic pour-over dripper on a glass server, stacked stoneware coffee cups, a small glass-and-wood pastry display case with baked pastries, and a sleek blank matte payment terminal.
Lighting & color: Bright, soft morning natural Japanese daylight streaming diagonally across the wooden bar, gentle warm highlights on ceramic and glass, natural skin tones, warm timber, cream plaster, and charcoal palette.
Camera: 35mm cinema lens, f/2.0 shallow depth of field, eye-level natural framing, subtle film grain. Clean open sunlit plaster-wall negative space in the upper-left third of the frame.
Strict constraints: Photorealistic live-action photography only, real human appearance, no anime or illustration style. Mandatory Rule #16 eye contact: subject MUST maintain unbroken direct eye contact straight into the camera lens (NO sideways glance, NO looking away from the camera, NO looking at off-screen staff). ZERO text, ZERO café logos, ZERO menu boards with readable writing, ZERO typography, ZERO UI overlays, ZERO watermarks anywhere in the image.
```

#### `VIDEO_CUT_1` (`L04_cut1_raw.mp4` | `0–10s` | Image Refs: `["tabi_l04_pov_poster.jpg", "TABI_Plus_L04_Storyboard_20s.jpg"]` — `[POV_POSTER_1M, STORYBOARD_6FRAME_20S]`)
```text
First-person POV live-action video continuing from the referenced 1m bust-up POV poster (tabi_l04_pov_poster.jpg) and 6-frame 20s storyboard (TABI_Plus_L04_Storyboard_20s.jpg) (framed tight at chest-up bust-up: medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level — never a distant wide shot), 16:9 widescreen, subtle natural handheld micro-movement.
Setting & lighting: Sunlit Kyoto specialty coffee shop wooden bar counter with pour-over coffee gear, matte ceramic cups, wooden pastry case, and blank card terminal in soft morning natural Japanese daylight.
Subject: The exact same real Japanese barista from tabi_l04_pov_poster.jpg (late 20s, dark charcoal canvas apron over rolled-sleeve off-white shirt, zero logos), photorealistic live-action footage, maintaining unbroken direct eye contact straight into the camera lens for the entire shot.
Second-by-second blocking:
- 0–3s: The barista looks warmly into the camera lens with a welcoming smile, gives a polite slight nod, and speaks a brief natural Japanese cafe greeting inviting the viewer's order.
- 3–8s: Silent listening beat — the barista remains completely silent, holding warm, attentive eye contact with natural blinking and relaxed posture while waiting for the viewer to speak.
- 8–10s: The barista nods naturally in confirmation and smoothly begins raising a polite open hand slightly toward the cafe seating area, holding this clean transition posture steadily through second 10.
Strict constraints: Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during greeting, during the 3–8s silent listening beat, and during the nod/response/gesture) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

#### `VIDEO_CUT_2` (`L04_cut2_raw.mp4` | `10–20s` | Refs: `["L04_cut1_lastframe.png"]` or `video_references: ["L04_cut1_raw.mp4"]`)
```text
Seamless direct continuation from the exact final frame of Cut 1 (identical real Japanese barista, dark charcoal canvas apron, off-white shirt, Kyoto wooden coffee bar, pour-over gear, morning daylight, eye-level camera angle, and shallow depth of field — zero jump cut, zero wardrobe or lighting shift), 16:9 widescreen, medium close-up (bust-up), 50mm lens, 1m face-to-face conversational distance, centered eye-level POV.
Second-by-second blocking:
- 0–3s (timeline 10–13s): Continuing smoothly from the open-hand gesture toward the seating area, the barista completes the polite motion and asks briefly in natural Japanese whether the order is for here.
- 3–8s (timeline 13–18s): The barista holds a warm, quiet listening beat for the viewer's reply, then nods cheerfully and gestures lightly toward the blank payment terminal on the counter.
- 8–10s (timeline 18–20s): The barista gives a warm smile and a polite slight nod to close the ordering moment naturally.
Strict constraints: Maintain 100% visual continuity with Cut 1's last frame. Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during speaking, during the silent listening beat, and during the nod/response) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

---

## L05: レストラン（入店〜注文〜お会計）

### 1. Visual Bible (L05 Continuity Lock)

| Dimension | Locked L05 Specification |
| :--- | :--- |
| **Location** | Intimate, warm Tokyo neighborhood ramen / izakaya shop at night — solid hinoki/cedar wood counter, softly glowing warm paper lantern (chochin) and dark indigo fabric noren curtain near the entrance, open kitchen steam softly blurred in the background. |
| **Lighting & Palette** | Warm tungsten evening glow from pendant lamps and soft paper lantern light, rich shadow falloff, authentic Japanese night-dining warmth (Casa BRUTUS editorial look). Warm cedar wood, deep indigo, matte stoneware, soft amber highlights. |
| **Character A (Restaurant Staff)** | Early-30s Japanese restaurant staff member standing behind the wooden counter. Energetic, warm, welcoming smile, clean dark indigo cotton work shirt/samue-style top and dark waist apron, neat hair, zero name badge. |
| **Character B (Recurring Traveler)** | Late-20s solo traveler (Slides 2–3): clean white T-shirt under an olive-green overshirt, compact charcoal-gray daypack. |
| **Key Props** | Minimalist wooden counter place setting (wooden chopsticks on ceramic rest, stoneware water cup), folded tactile Japanese paper menu (blank/soft-focus calligraphy in `KEYFRAME_CLEAN`), steaming ceramic bowl of specialty ramen (Slide 3). |
| **Camera & Optics** | 35mm cinema lens, `f/2.0` shallow depth of field, eye-level natural framing, subtle film grain, `16:9`. |

### 2. Slide Storyboard Table (L05)

| Asset ID / Template | Shot Type | Subject & Blocking | Exact Japanese Text (Layer 1 SSOT) | Negative Space & Composition |
| :--- | :--- | :--- | :--- | :--- |
| **`L05_keyframe_clean`** (`KEYFRAME_CLEAN`) | Medium eye-level POV (16:9) | Energetic, friendly Japanese restaurant staff standing behind the warm cedar counter slightly right-of-center, looking directly into the lens; stoneware water cup, chopstick rest, and folded textured paper menu on the counter; warm lantern glow behind. | **NONE (ZERO text, ZERO logos, ZERO UI)** | Warm dark-wood / softly lit architectural negative space in the **upper-left** third. |
| **Slide 1: `L05_slide1_cover`** (`SLIDE_COVER`) | Base: `KEYFRAME_CLEAN` | Exact preservation of `KEYFRAME_CLEAN` staff, warm cedar counter, lantern glow, and evening ambiance. | Eyebrow: `TABI+ \| LESSON 05`<br>Title JA: `レストラン`<br>Subtitle EN: `Seating, Ordering & Paying the Bill` | High-contrast clean light editorial typography in **upper-left** dark-warm negative space. |
| **Slide 2: `L05_slide2_phrases`** (`SLIDE_PHRASES`) | 3-panel vertical triptych (16:9) | **L**: Traveler stepping past the indigo noren curtain holding up one finger warmly to show party size.<br>**C**: Traveler seated at the cedar counter looking at a paper menu and asking the attentive staff member.<br>**R**: Traveler catching the staff's eye across the counter after finishing their meal with a polite hand raise. | Pill 1: `ふたりです。` (*Two people.*)<br>Pill 2: `これと これ、おねがいします。` (*This and this, please.*)<br>Pill 3: `おみず、おねがいします。 / おかいけい、おねがいします。` (*Water, please. / Check, please.*) | Crisp off-white gutters; frosted translucent pills anchored at lower third of each panel. |
| **Slide 3: `L05_slide3_roleplay`** (`SLIDE_ROLEPLAY`) | 2x2 film-still grid (16:9) | **P1 (TL)**: Staff welcoming Traveler energetically near the entrance; Traveler raising one finger.<br>**P2 (TR)**: Staff gesturing warmly toward an open cedar counter seat.<br>**P3 (BL)**: Seated Traveler pointing gently toward the menu while asking; Staff smiling and indicating the house specialty.<br>**P4 (BR)**: Traveler nodding happily to place the order as Staff responds briskly. | P1: `いらっしゃいませ！ なんにんですか？` / `ふたりです。`<br>P2: `こちらへ どうぞ！`<br>P3: `すみません。これと これ、おねがいします。` / `おみず、おねがいします。`<br>P4: `すみません。おかいけい、おねがいします。` | Thin off-white gutters; understated editorial speech bubbles away from faces. |
| **Slide 4: `L05_slide4_challenge`** (`SLIDE_CHALLENGE`) | Direct 1st-person POV (16:9) | Friendly Japanese restaurant staff looking warmly into the camera from behind the cedar counter, waiting for the learner's party size (grounded in L05 Mission 1: two people). | Card Header: `MISSION 05`<br>Visual cues ONLY: two minimalist person-silhouette icons + `?` (**NO full answer sentence**) | Compact frosted-glass card in **upper-left** negative space; model answer (`ふたりです。`) omitted. |

### 3. 20-Second 2-Cut POV Video Timecode (L05)

| Cut & Timecode | Visual Blocking (Camera & Actor) | Native Lip-Synced Video Audio & Room Tone (AAC Preserved) |
| :--- | :--- | :--- |
| **Cut 1** `00:00–00:03` | Starting from `tabi_l05_pov_poster.jpg` + `TABI_Plus_L05_Storyboard_20s.jpg` at eye-level POV across the warm cedar counter, the Japanese staff member greets the viewer energetically with a bright smile and polite nod. | `00:00.4–00:02.8`: Native lip-synced staff greeting (`いらっしゃいませ！ なんにんですか？`). |
| **Cut 1** `00:03–00:08` | **5s Silent Student Beat**: Staff remains silent, holding warm, cheerful eye contact with natural blinking and an attentive nod while waiting for the learner to answer. | `00:03.0–00:08.0`: **Silent window (5.0s)** — learner speaks (`ひとりです。` or Mission 1 `ふたりです。`). |
| **Cut 1** `00:08–00:10` | Staff smiles widely, nods briskly in understanding, and smoothly sweeps an open right palm toward the cedar counter seating, holding the transition pose cleanly at `00:10.0`. | `00:08.2–00:09.8`: Staff seating cue (`こちらへ どうぞ！`). |
| **Cut 2** `00:10–00:13` *(0–3s)* | Seamless last-frame continuation with zero jump cut: staff gently places/indicates the folded paper menu on the cedar counter with a welcoming gesture while speaking briefly in Japanese. | `00:10.2–00:12.8`: Native lip-synced staff prompt (`こちらへ どうぞ！ ごちゅうもんは？`). |
| **Cut 2** `00:13–00:18` *(3–8s)* | Staff maintains unbroken direct camera-lens eye contact during a friendly silent listening beat for the learner's order (`これと これ、おねがいします。`) or Mission 2 check request (`おかいけい、おねがいします。`). | `00:13.0–00:17.8`: Student order/check turn (`これと これ、おねがいします。` / `おかいけい、おねがいします。`) + staff confirmation (`はい、ありがとうございます！`). |
| **Cut 2** `00:18–00:20` *(8–10s)* | Staff gives an energetic, reassuring nod and warm smile to close the interaction naturally. | `00:18.0–00:19.8`: Warm closing beat (`少々お待ちください！`). |

### 4. Ready-to-Run Prompts (L05)

#### `KEYFRAME_CLEAN` (`L05_keyframe_clean.png` | `16:9` | Image Refs: None)
```text
Editorial live-action photograph in the style of Casa BRUTUS and Kinfolk magazine, 16:9 widescreen composition.
Setting: An intimate, authentic Tokyo neighborhood ramen and izakaya restaurant at night — warm solid cedar wood counter in the foreground, subtle indigo fabric noren curtain and softly glowing warm paper lantern in the softly blurred background, gentle steam rising far behind.
Subject: A real Japanese restaurant staff member (early 30s) standing naturally behind the cedar counter slightly right-of-center, wearing a neat dark indigo cotton work shirt and dark waist apron with zero logos and zero name badge. Warm, energetic, welcoming smile, natural posture, maintaining unbroken direct eye contact straight into the camera lens at eye level.
Props & environment details: On the clean cedar counter sit a matte stoneware water cup, wooden chopsticks on a minimal ceramic rest, and a closed textured cream paper menu with no visible writing.
Lighting & color: Warm amber evening pendant lighting and soft paper lantern glow, rich cinematic shadow falloff, balanced natural skin tones, warm cedar wood, deep indigo, and dark charcoal tones.
Camera: 35mm cinema lens, f/2.0 shallow depth of field, eye-level natural framing, subtle film grain. Clean open dimly lit architectural wood negative space in the upper-left third of the frame.
Strict constraints: Photorealistic live-action photography only, real human appearance, no anime or illustration style. Mandatory Rule #16 eye contact: subject MUST maintain unbroken direct eye contact straight into the camera lens (NO sideways glance, NO looking away from the camera, NO looking at off-screen staff). ZERO text, ZERO menu writing, ZERO wall posters with characters, ZERO logos, ZERO typography, ZERO UI overlays, ZERO watermarks anywhere in the image.
```

#### `VIDEO_CUT_1` (`L05_cut1_raw.mp4` | `0–10s` | Image Refs: `["tabi_l05_pov_poster.jpg", "TABI_Plus_L05_Storyboard_20s.jpg"]` — `[POV_POSTER_1M, STORYBOARD_6FRAME_20S]`)
```text
First-person POV live-action video continuing from the referenced 1m bust-up POV poster (tabi_l05_pov_poster.jpg) and 6-frame 20s storyboard (TABI_Plus_L05_Storyboard_20s.jpg) (framed tight at chest-up bust-up: medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level — never a distant wide shot), 16:9 widescreen, subtle natural handheld micro-movement.
Setting & lighting: Intimate Tokyo cedar-counter ramen and izakaya restaurant at night bathed in warm amber pendant and paper lantern light, stoneware water cup, chopstick rest, and closed textured paper menu on the counter.
Subject: The exact same real Japanese restaurant staff member from tabi_l05_pov_poster.jpg (early 30s, dark indigo cotton work shirt, dark waist apron, zero logos), photorealistic live-action footage, maintaining unbroken direct eye contact straight into the camera lens for the entire shot.
Second-by-second blocking:
- 0–3s: The staff member looks brightly into the camera lens, gives an energetic polite nod, and speaks a cheerful welcoming Japanese restaurant greeting.
- 3–8s: Silent listening beat — the staff member remains completely silent, holding warm, friendly eye contact with natural blinking and an attentive expression while waiting for the viewer to speak.
- 8–10s: The staff member nods cheerfully in recognition and smoothly opens a welcoming right palm toward the cedar counter seats, holding this clean transition posture steadily through second 10.
Strict constraints: Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during greeting, during the 3–8s silent listening beat, and during the nod/response/gesture) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

#### `VIDEO_CUT_2` (`L05_cut2_raw.mp4` | `10–20s` | Refs: `["L05_cut1_lastframe.png"]` or `video_references: ["L05_cut1_raw.mp4"]`)
```text
Seamless direct continuation from the exact final frame of Cut 1 (identical real Japanese restaurant staff member, dark indigo work shirt, dark apron, cedar counter, stoneware cup, warm evening lantern lighting, eye-level camera angle, and shallow depth of field — zero jump cut, zero wardrobe or lighting shift), 16:9 widescreen, medium close-up (bust-up), 50mm lens, 1m face-to-face conversational distance, centered eye-level POV.
Second-by-second blocking:
- 0–3s (timeline 10–13s): Continuing smoothly from the welcoming counter gesture, the staff member gently touches the textured paper menu on the cedar counter and speaks briefly in warm, natural Japanese to recommend a dish.
- 3–8s (timeline 13–18s): Keeping unbroken direct eye contact straight into the camera lens, the staff member holds a friendly, attentive smile during a quiet listening beat for the viewer's order or check request, then nods crisply in confirmation.
- 8–10s (timeline 18–20s): The staff member gives a warm, reassuring smile and a neat polite Japanese bow to close the interaction naturally.
Strict constraints: Maintain 100% visual continuity with Cut 1's last frame. Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during speaking, during the silent listening beat, and during the nod/response) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

---

## L06: 駅・道案内（乗り換え＆現在地）

### 1. Visual Bible (L06 Continuity Lock)

| Dimension | Locked L06 Specification |
| :--- | :--- |
| **Location** | Bright, clean Kyoto subway station ticket-gate concourse in the afternoon — pale architectural stone tiles, brushed stainless steel and glass station attendant booth/window, softly blurred automated ticket gates and bright sunlit exit staircase in the background. |
| **Lighting & Palette** | Crisp afternoon natural Japanese daylight pouring down from the station exit stairwell blended with clean architectural concourse illumination. Cool slate, pale concrete, crisp navy uniform, soft warm daylight accents. |
| **Character A (Station Attendant)** | Mid-30s Japanese railway station attendant standing calmly beside the open glass ticket-gate window. Helpful, reassuring expression, crisp dark-navy tailored railway uniform jacket, white collared shirt, muted navy tie, neat capless/standard station look, blank lapel badge (zero personal names). |
| **Character B (Recurring Traveler)** | Late-20s solo traveler (Slides 2–3): clean white T-shirt under an olive-green overshirt, compact charcoal-gray daypack, holding a smartphone. |
| **Key Props** | Smartphone in Traveler's hand (showing a clean map route in Slides 2–3; no phone/text visible in `KEYFRAME_CLEAN`), folded pocket Kyoto city transit guide on the station counter ledge, softly blurred station exit wayfinding in the deep background. |
| **Camera & Optics** | 35mm cinema lens, `f/2.0` shallow depth of field, eye-level natural framing, subtle film grain, `16:9`. |

### 2. Slide Storyboard Table (L06)

| Asset ID / Template | Shot Type | Subject & Blocking | Exact Japanese Text (Layer 1 SSOT) | Negative Space & Composition |
| :--- | :--- | :--- | :--- | :--- |
| **`L06_keyframe_clean`** (`KEYFRAME_CLEAN`) | Medium eye-level POV (16:9) | Helpful Japanese station attendant standing beside the clean brushed-steel/glass station booth slightly right-of-center, looking warmly into the lens; sunlit Kyoto subway concourse and softly blurred exit stairwell behind. | **NONE (ZERO text, ZERO logos, ZERO UI)** | Open sunlit pale-concrete concourse negative space in the **upper-left** third. |
| **Slide 1: `L06_slide1_cover`** (`SLIDE_COVER`) | Base: `KEYFRAME_CLEAN` | Exact preservation of `KEYFRAME_CLEAN` station attendant, ticket-gate concourse, afternoon daylight, and background. | Eyebrow: `TABI+ \| LESSON 06`<br>Title JA: `駅・道案内`<br>Subtitle EN: `Stations, Exits & Directions` | Clean Casa BRUTUS / Kinfolk typography in **upper-left** negative space; zero overlap with attendant's face. |
| **Slide 2: `L06_slide2_phrases`** (`SLIDE_PHRASES`) | 3-panel vertical triptych (16:9) | **L**: Traveler showing a map on their smartphone to the attentive station attendant near the ticket gate.<br>**C**: Traveler glancing lightly at their wristwatch/phone while asking the attendant about travel time.<br>**R**: Traveler gesturing toward the bright sunlit station exit stairs while checking walking distance with the attendant. | Pill 1: `しぶやえきは どこですか？` (*Where is Shibuya Station?*)<br>Pill 2: `ここですか？ / ちかいですか？` (*Here? / Is it close?*)<br>Pill 3: `あるいて 5ふんです。` (*It's a 5-minute walk.*) | Crisp thin off-white gutters; frosted translucent pills anchored at lower third of each panel. |
| **Slide 3: `L06_slide3_roleplay`** (`SLIDE_ROLEPLAY`) | 2x2 film-still grid (16:9) | **P1 (TL)**: Over-the-shoulder of Traveler approaching the station attendant with smartphone map in hand.<br>**P2 (TR)**: Attendant smiling and gesturing politely toward Exit 2 (`2番出口`) direction with an open hand.<br>**P3 (BL)**: Traveler looking attentively and asking about the time from the station.<br>**P4 (BR)**: Attendant gesturing calmly with a reassuring smile; Traveler bowing slightly in gratitude. | P1: `すみません。しぶやえきは どこですか？`<br>P2: `まっすぐです。`<br>P3: `ちかいですか？` / `はい、あるいて 5ふんです。`<br>P4: `ここですか？` / `はい、そうです！` | Thin off-white gutters; understated editorial speech bubbles placed away from faces. |
| **Slide 4: `L06_slide4_challenge`** (`SLIDE_CHALLENGE`) | Direct 1st-person POV (16:9) | Station attendant looking warmly straight into the camera beside the ticket-gate booth, waiting for the learner to ask directions (grounded in L06 Mission 1: where Shibuya Station is). | Card Header: `MISSION 06`<br>Visual cues ONLY: minimalist torii-gate icon + directional arrow + `?` (**NO full answer sentence**) | Compact frosted-glass card in **upper-left** negative space; model answer (`すみません。しぶやえきは どこですか？`) omitted. |

### 3. 20-Second 2-Cut POV Video Timecode (L06)

| Cut & Timecode | Visual Blocking (Camera & Actor) | Native Lip-Synced Video Audio & Room Tone (AAC Preserved) |
| :--- | :--- | :--- |
| **Cut 1** `00:00–00:03` | Starting from `tabi_l06_pov_poster.jpg` + `TABI_Plus_L06_Storyboard_20s.jpg` at eye-level POV by the Kyoto station attendant booth, the attendant makes warm direct eye contact, gives a polite slight nod, and invites the viewer's question. | `00:00.5–00:02.4`: Native lip-synced attendant greeting (`こんにちは。`). |
| **Cut 1** `00:03–00:08` | **5s Silent Student Beat**: Attendant remains silent, holding calm, attentive eye contact with natural blinking and a subtle encouraging lean forward while waiting for the learner to speak. | `00:03.0–00:08.0`: **Silent window (5.0s)** — learner speaks Mission 1 (`すみません。しぶやえきは どこですか？`). |
| **Cut 1** `00:08–00:10` | Attendant nods warmly in recognition and smoothly raises an open polite hand toward the sunlit station exit corridor, holding this transition gesture steadily through `00:10.0`. | `00:08.2–00:09.6`: Attendant acknowledgement (`はい！`). |
| **Cut 2** `00:10–00:13` *(0–3s)* | Seamless last-frame continuation with zero jump cut: attendant extends the open-palm gesture clearly toward the exit stairwell while speaking calmly in Japanese. | `00:10.2–00:12.6`: Native lip-synced attendant direction (`まっすぐです。`). |
| **Cut 2** `00:13–00:18` *(3–8s)* | Attendant maintains unbroken direct camera-lens eye contact during a calm listening beat for the learner's follow-up (`ちかいですか？` / Mission 2 `ちかいですか？ ここですか？`), then nods with a reassuring smile. | `00:13.2–00:17.8`: Student follow-up (Mission 2 `ちかいですか？ ここですか？`) + attendant answer (`はい、あるいて 5ふんです。`). |
| **Cut 2** `00:18–00:20` *(8–10s)* | Attendant gives a warm smile and a polite slight Japanese bow to send the traveler on their way. | `00:18.0–00:19.8`: Polite closing beat (`はい、そうです！`). |

### 4. Ready-to-Run Prompts (L06)

#### `KEYFRAME_CLEAN` (`L06_keyframe_clean.png` | `16:9` | Image Refs: None)
```text
Editorial live-action photograph in the style of Casa BRUTUS and Kinfolk magazine, 16:9 widescreen composition.
Setting: A bright, clean Kyoto subway station ticket-gate concourse in the afternoon — pale architectural stone floors, brushed stainless steel and glass station attendant booth ledge in the foreground, automated ticket gates and a sunlit exit stairwell softly blurred in natural bokeh in the background.
Subject: A real Japanese railway station attendant (mid 30s) standing naturally beside the open station booth slightly right-of-center, wearing a crisp dark-navy tailored railway uniform jacket, white collared shirt, muted navy tie, and a small blank lapel pin with zero personal names. Calm, helpful, reassuring expression, maintaining unbroken direct eye contact straight into the camera lens at eye level.
Props & environment details: A neatly folded plain pocket transit map resting on the clean stainless counter ledge beside the glass partition; softly blurred commuters moving far in the distance.
Lighting & color: Crisp afternoon natural Japanese daylight streaming down from the station exit stairwell blended with clean architectural concourse lighting, balanced natural skin tones, pale concrete, brushed steel, and deep navy palette.
Camera: 35mm cinema lens, f/2.0 shallow depth of field, eye-level natural framing, subtle film grain. Clean open sunlit concrete-wall negative space in the upper-left third of the frame.
Strict constraints: Photorealistic live-action photography only, real human appearance, no anime or illustration style. Mandatory Rule #16 eye contact: subject MUST maintain unbroken direct eye contact straight into the camera lens (NO sideways glance, NO looking away from the camera, NO looking at off-screen staff). ZERO text, ZERO readable station signage, ZERO exit numbers, ZERO logos, ZERO typography, ZERO UI overlays, ZERO watermarks anywhere in the image. Keep distant environmental signage softly blurred in bokeh.
```

#### `VIDEO_CUT_1` (`L06_cut1_raw.mp4` | `0–10s` | Image Refs: `["tabi_l06_pov_poster.jpg", "TABI_Plus_L06_Storyboard_20s.jpg"]` — `[POV_POSTER_1M, STORYBOARD_6FRAME_20S]`)
```text
First-person POV live-action video continuing from the referenced 1m bust-up POV poster (tabi_l06_pov_poster.jpg) and 6-frame 20s storyboard (TABI_Plus_L06_Storyboard_20s.jpg) (framed tight at chest-up bust-up: medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level — never a distant wide shot), 16:9 widescreen, subtle natural handheld micro-movement.
Setting & lighting: Bright Kyoto subway station ticket-gate concourse in crisp afternoon natural Japanese daylight, brushed steel station booth ledge with a folded plain transit map, softly blurred exit stairwell and distant commuters behind.
Subject: The exact same real Japanese station attendant from tabi_l06_pov_poster.jpg (mid 30s, crisp dark-navy uniform jacket, white collared shirt, navy tie, zero name badge), photorealistic live-action footage, maintaining unbroken direct eye contact straight into the camera lens for the entire shot.
Second-by-second blocking:
- 0–3s: The station attendant looks warmly into the camera lens, offers a polite slight nod, and speaks a brief helpful Japanese greeting.
- 3–8s: Silent listening beat — the station attendant remains completely silent, holding attentive, reassuring eye contact with natural blinking and calm posture while waiting for the viewer to speak.
- 8–10s: The station attendant nods naturally in recognition and smoothly begins raising a polite open right palm toward the sunlit station exit corridor, holding this clean transition posture steadily through second 10.
Strict constraints: Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during greeting, during the 3–8s silent listening beat, and during the nod/response/gesture) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

#### `VIDEO_CUT_2` (`L06_cut2_raw.mp4` | `10–20s` | Refs: `["L06_cut1_lastframe.png"]` or `video_references: ["L06_cut1_raw.mp4"]`)
```text
Seamless direct continuation from the exact final frame of Cut 1 (identical real Japanese station attendant, dark-navy uniform jacket, white shirt, navy tie, Kyoto subway station booth, sunlit concourse, afternoon lighting, eye-level camera angle, and shallow depth of field — zero jump cut, zero wardrobe or lighting shift), 16:9 widescreen, medium close-up (bust-up), 50mm lens, 1m face-to-face conversational distance, centered eye-level POV.
Second-by-second blocking:
- 0–3s (timeline 10–13s): Continuing smoothly from the raised open-palm gesture toward the exit corridor, the attendant guides the viewer clearly with a polite directional hand motion while speaking briefly in calm, natural Japanese.
- 3–8s (timeline 13–18s): The attendant lowers their hand naturally and holds an attentive, reassuring silent listening beat for the viewer's follow-up duration question, then nods warmly in response.
- 8–10s (timeline 18–20s): The attendant offers a warm smile and a polite slight Japanese bow to conclude the directions naturally.
Strict constraints: Maintain 100% visual continuity with Cut 1's last frame. Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during speaking, during the silent listening beat, and during the nod/response) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

---

## L07: ショッピング（サイズ・試着・免税）

### 1. Visual Bible (L07 Continuity Lock)

| Dimension | Locked L07 Specification |
| :--- | :--- |
| **Location** | Curated, serene Japanese select shop in Omotesando or Nakagyo-ku, Kyoto — pale cedar shelving, minimalist matte-black clothing rack holding indigo-dyed cotton jackets and neutral linen shirts, ceramic vessels on a wooden display table, soft linen fitting-room curtain in the deeper background. |
| **Lighting & Palette** | Soft, diffused afternoon natural Japanese daylight through tall minimalist storefront glass. Casa BRUTUS / Kinfolk palette: warm cedar, deep aizome indigo, unbleached ecru linen, matte stoneware gray. |
| **Character A (Select Shop Staff)** | Late-20s Japanese select shop staff member standing gracefully beside the wooden display table and clothing rack. Warm, approachable, understated style: relaxed ecru linen shirt over dark tailored trousers, zero name badge or brand logos. |
| **Character B (Recurring Traveler)** | Late-20s solo traveler (Slides 2–3): clean white T-shirt under an olive-green overshirt, compact charcoal-gray daypack. |
| **Key Props** | Neatly hung indigo-dyed Japanese cotton jacket on a wooden hanger, minimalist ceramic tableware on the display table, sleek passport cover (for tax-free beat in Slide 3), soft linen fitting-room curtain visible in the back. |
| **Camera & Optics** | 35mm cinema lens, `f/2.0` shallow depth of field, eye-level natural framing, subtle film grain, `16:9`. |

### 2. Slide Storyboard Table (L07)

| Asset ID / Template | Shot Type | Subject & Blocking | Exact Japanese Text (Layer 1 SSOT) | Negative Space & Composition |
| :--- | :--- | :--- | :--- | :--- |
| **`L07_keyframe_clean`** (`KEYFRAME_CLEAN`) | Medium eye-level POV (16:9) | Stylish, approachable Japanese select shop staff standing naturally beside the wooden display table and indigo jacket rack slightly right-of-center, looking warmly into the lens; soft linen fitting-room curtain blurred in the background. | **NONE (ZERO text, ZERO logos, ZERO UI)** | Open sunlit pale-plaster gallery wall negative space in the **upper-left** third. |
| **Slide 1: `L07_slide1_cover`** (`SLIDE_COVER`) | Base: `KEYFRAME_CLEAN` | Exact preservation of `KEYFRAME_CLEAN` shop staff, indigo jackets, cedar shelves, and diffused afternoon light. | Eyebrow: `TABI+ \| LESSON 07`<br>Title JA: `ショッピング`<br>Subtitle EN: `Sizes, Fitting Rooms & Tax-Free` | Minimal editorial typography in **upper-left** negative space; zero overlap with staff's face. |
| **Slide 2: `L07_slide2_phrases`** (`SLIDE_PHRASES`) | 3-panel vertical triptych (16:9) | **L**: Traveler holding an indigo jacket on a wooden hanger and asking the attentive shop staff about sizes.<br>**C**: Traveler gesturing lightly toward the soft linen fitting-room curtain in the back while holding the jacket.<br>**R**: Traveler at the wooden shop counter holding a neat passport cover while checking tax-free eligibility with staff. | Pill 1: `これは いくらですか？` (*How much is this?*)<br>Pill 2: `Mサイズは ありますか？` (*Do you have size M?*)<br>Pill 3: `めんぜい、いいですか？ / これ、ください。` (*Tax-free okay? / This one, please.*) | Crisp thin off-white gutters; frosted translucent pills anchored at lower third of each panel. |
| **Slide 3: `L07_slide3_roleplay`** (`SLIDE_ROLEPLAY`) | 2x2 film-still grid (16:9) | **P1 (TL)**: Traveler gently holding the indigo jacket and asking the staff for size M.<br>**P2 (TR)**: Staff smiling warmly and presenting the jacket on a wooden hanger with both hands.<br>**P3 (BL)**: Traveler asking to try it on; Staff gesturing politely toward the linen fitting-room curtain in the back.<br>**P4 (BR)**: At the wooden counter, Traveler asking about tax-free; Staff nodding warmly as Traveler touches their passport. | P1: `すみません。これは いくらですか？` / `5,000えんです。`<br>P2: `Mサイズは ありますか？` / `はい、あります！ どうぞ。`<br>P3: `めんぜい、いいですか？` / `はい、だいじょうぶです。`<br>P4: `これ、ください。` | Thin off-white gutters; understated editorial speech bubbles placed away from faces. |
| **Slide 4: `L07_slide4_challenge`** (`SLIDE_CHALLENGE`) | Direct 1st-person POV (16:9) | Select shop staff looking warmly straight into the camera beside the indigo jacket rack, waiting for the learner to ask the price (grounded in L07 Mission 1: asking how much it is). | Card Header: `MISSION 07`<br>Visual cues ONLY: minimalist jacket-hanger icon + `S` + `?` (**NO full answer sentence**) | Compact frosted-glass card in **upper-left** negative space; model answer (`すみません。これは いくらですか？`) omitted. |

### 3. 20-Second 2-Cut POV Video Timecode (L07)

| Cut & Timecode | Visual Blocking (Camera & Actor) | Native Lip-Synced Video Audio & Room Tone (AAC Preserved) |
| :--- | :--- | :--- |
| **Cut 1** `00:00–00:03` | Starting from `tabi_l07_pov_poster.jpg` + `TABI_Plus_L07_Storyboard_20s.jpg` at eye-level POV in the Kyoto/Omotesando select shop, the Japanese staff member smiles warmly, offers a polite slight nod, and greets the viewer. | `00:00.5–00:02.4`: Native lip-synced staff greeting (`いらっしゃいませ。`). |
| **Cut 1** `00:03–00:08` | **5s Silent Student Beat**: Staff remains silent, holding warm, approachable eye contact with natural blinking and calm posture while waiting for the learner to speak. | `00:03.0–00:08.0`: **Silent window (5.0s)** — learner speaks Mission 1 (`すみません。これは いくらですか？`) or (`Mサイズは ありますか？`). |
| **Cut 1** `00:08–00:10` | Staff nods warmly in recognition and smoothly reaches toward the neatly hung indigo jacket on the rack, holding this poised transition gesture steadily at `00:10.0`. | `00:08.2–00:09.8`: Staff reply (`はい、5,000えんです。`). |
| **Cut 2** `00:10–00:13` *(0–3s)* | Seamless last-frame continuation with zero jump cut: staff lifts/presents the indigo jacket on its wooden hanger politely toward the camera while speaking warmly in Japanese. | `00:10.2–00:12.6`: Native lip-synced staff presentation (`はい、あります！ どうぞ。`). |
| **Cut 2** `00:13–00:18` *(3–8s)* | Staff maintains unbroken direct camera-lens eye contact during an attentive listening beat for the learner's tax-free/purchase request (Mission 2 `めんぜい、いいですか？ これ、ください。`), then nods warmly. | `00:13.0–00:17.8`: Student turn (Mission 2 `めんぜい、いいですか？ これ、ください。`) + staff response (`はい、だいじょうぶです。`). |
| **Cut 2** `00:18–00:20` *(8–10s)* | Staff offers a warm, unhurried smile and polite slight Japanese bow to close the interaction naturally. | `00:18.0–00:19.8`: Polite closing beat (`ありがとうございます！`). |

### 4. Ready-to-Run Prompts (L07)

#### `KEYFRAME_CLEAN` (`L07_keyframe_clean.png` | `16:9` | Image Refs: None)
```text
Editorial live-action photograph in the style of Casa BRUTUS and Kinfolk magazine, 16:9 widescreen composition.
Setting: A serene, curated Japanese select shop in Omotesando or central Kyoto — pale cedar wood shelving, a minimalist matte-black rack displaying indigo-dyed cotton jackets and ecru linen garments, ceramic vessels on a low oak display table, and a soft off-white linen fitting-room curtain softly blurred in the background.
Subject: A real Japanese select shop staff member (late 20s) standing naturally beside the indigo jacket rack slightly right-of-center, wearing a relaxed ecru linen collared shirt and dark tailored trousers with zero logos and zero name badge. Warm, refined, approachable smile, maintaining unbroken direct eye contact straight into the camera lens at eye level.
Props & environment details: Deep indigo-dyed Japanese cotton jacket hanging neatly on a pale wooden hanger in the foreground rack, handmade matte stoneware bowls on the adjacent cedar shelf.
Lighting & color: Soft, diffused afternoon natural Japanese daylight through tall storefront windows, balanced natural skin tones, warm cedar, deep aizome indigo, unbleached ecru, and soft plaster neutrals.
Camera: 35mm cinema lens, f/2.0 shallow depth of field, eye-level natural framing, subtle film grain. Clean open sunlit plaster-wall negative space in the upper-left third of the frame.
Strict constraints: Photorealistic live-action photography only, real human appearance, no anime or illustration style. Mandatory Rule #16 eye contact: subject MUST maintain unbroken direct eye contact straight into the camera lens (NO sideways glance, NO looking away from the camera, NO looking at off-screen staff). ZERO text, ZERO brand tags, ZERO price labels, ZERO tax-free stickers, ZERO typography, ZERO UI overlays, ZERO watermarks anywhere in the image.
```

#### `VIDEO_CUT_1` (`L07_cut1_raw.mp4` | `0–10s` | Image Refs: `["tabi_l07_pov_poster.jpg", "TABI_Plus_L07_Storyboard_20s.jpg"]` — `[POV_POSTER_1M, STORYBOARD_6FRAME_20S]`)
```text
First-person POV live-action video continuing from the referenced 1m bust-up POV poster (tabi_l07_pov_poster.jpg) and 6-frame 20s storyboard (TABI_Plus_L07_Storyboard_20s.jpg) (framed tight at chest-up bust-up: medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level — never a distant wide shot), 16:9 widescreen, subtle natural handheld micro-movement.
Setting & lighting: Curated Japanese select shop in soft diffused afternoon natural daylight, pale cedar shelves, indigo-dyed cotton jackets on a matte-black rack, and a softly blurred linen fitting-room curtain in the back.
Subject: The exact same real Japanese select shop staff member from tabi_l07_pov_poster.jpg (late 20s, relaxed ecru linen shirt, dark tailored trousers, zero logos, zero name badge), photorealistic live-action footage, maintaining unbroken direct eye contact straight into the camera lens for the entire shot.
Second-by-second blocking:
- 0–3s: The shop staff member smiles warmly into the camera lens, offers a gentle polite bow, and speaks a brief welcoming Japanese greeting.
- 3–8s: Silent listening beat — the shop staff member remains completely silent, holding warm, attentive eye contact with natural blinking and calm posture while waiting for the viewer to speak.
- 8–10s: The shop staff member nods warmly in understanding and smoothly reaches a polite hand toward the indigo-dyed jacket hanging on the rack beside them, holding this clean transition posture steadily through second 10.
Strict constraints: Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during greeting, during the 3–8s silent listening beat, and during the nod/response/gesture) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

#### `VIDEO_CUT_2` (`L07_cut2_raw.mp4` | `10–20s` | Refs: `["L07_cut1_lastframe.png"]` or `video_references: ["L07_cut1_raw.mp4"]`)
```text
Seamless direct continuation from the exact final frame of Cut 1 (identical real Japanese select shop staff member, ecru linen shirt, dark trousers, indigo jacket rack, pale cedar shelves, linen fitting-room curtain, afternoon daylight, eye-level camera angle, and shallow depth of field — zero jump cut, zero wardrobe or lighting shift), 16:9 widescreen, medium close-up (bust-up), 50mm lens, 1m face-to-face conversational distance, centered eye-level POV.
Second-by-second blocking:
- 0–3s (timeline 10–13s): Continuing smoothly from touching the wooden hanger, the staff member gently presents the indigo cotton jacket forward with both hands while speaking warmly in natural Japanese.
- 3–8s (timeline 13–18s): The staff member holds a calm, attentive silent listening beat for the viewer's follow-up request, then nods reassuringly and opens a polite hand toward the linen fitting-room curtain in the back.
- 8–10s (timeline 18–20s): The staff member offers a warm, gracious smile and a polite slight Japanese bow to conclude the interaction naturally.
Strict constraints: Maintain 100% visual continuity with Cut 1's last frame. Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during speaking, during the silent listening beat, and during the nod/response) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

---

## L08: お願い・トラブル（写真・ゆっくり・アレルギー）

### 1. Visual Bible (L08 Continuity Lock)

| Dimension | Locked L08 Specification |
| :--- | :--- |
| **Location** | Calm, sunlit Kyoto neighborhood dining cafe / shokudo by a timber-framed window in the early afternoon — pale oak dining table, woven wooden chairs, soft translucent shoji/linen curtain diffusing gentle daylight, warm plaster wall behind. |
| **Lighting & Palette** | Soft, tranquil early-afternoon natural Japanese daylight filtering through the window onto the oak table. Casa BRUTUS / Kinfolk palette: warm pale oak, soft cream linen, muted terracotta/stoneware, gentle sage green. |
| **Character A (Dining Cafe Staff)** | Early-30s Japanese cafe/shokudo staff member standing attentively beside the window table. Calm, deeply reassuring, patient expression, neat warm-beige linen apron over a clean white cotton shirt, zero name badge or logos. |
| **Character B (Recurring Traveler)** | Late-20s solo traveler (Slides 2–3): clean white T-shirt under an olive-green overshirt, compact charcoal-gray daypack resting on the adjacent chair. |
| **Key Props** | Minimalist ceramic cup of roasted green tea (hojicha) on a wooden coaster, closed textured linen-bound menu on the oak table (zero readable text in `KEYFRAME_CLEAN`), small ceramic sauce dish on a wooden tray (Slide 3). |
| **Camera & Optics** | 35mm cinema lens, `f/2.0` shallow depth of field, eye-level seated-table POV framing, subtle film grain, `16:9`. |

### 2. Slide Storyboard Table (L08)

| Asset ID / Template | Shot Type | Subject & Blocking | Exact Japanese Text (Layer 1 SSOT) | Negative Space & Composition |
| :--- | :--- | :--- | :--- | :--- |
| **`L08_keyframe_clean`** (`KEYFRAME_CLEAN`) | Medium eye-level seated POV (16:9) | Kind, patient Japanese cafe/shokudo staff member standing calmly beside the sunlit oak window table slightly right-of-center, looking warmly into the lens; ceramic hojicha teacup and closed textured menu on the table. | **NONE (ZERO text, ZERO logos, ZERO UI)** | Open sunlit pale-plaster and soft window-curtain negative space in the **upper-left** third. |
| **Slide 1: `L08_slide1_cover`** (`SLIDE_COVER`) | Base: `KEYFRAME_CLEAN` | Exact preservation of `KEYFRAME_CLEAN` staff, sunlit Kyoto window table, ceramic teacup, and gentle afternoon light. | Eyebrow: `TABI+ \| LESSON 08`<br>Title JA: `お願い・トラブル`<br>Subtitle EN: `Polite Requests, Slowing Down & Allergies` | Restrained editorial typography in **upper-left** negative space; zero overlap with staff's face. |
| **Slide 2: `L08_slide2_phrases`** (`SLIDE_PHRASES`) | 3-panel vertical triptych (16:9) | **L**: Traveler leaning slightly forward with a gentle open-hand gesture asking the patient staff to repeat slowly.<br>**C**: Traveler calmly pointing to the menu while gently waving a hand to explain a food allergy to the attentive staff.<br>**R**: Traveler approaching the reassuring staff member calmly to ask for help with a small issue. | Pill 1: `もういちど おねがいします。 / ゆっくり おねがいします。` (*One more time, please. / Slowly, please.*)<br>Pill 2: `しゃしん、いいですか？` (*Is a photo okay?*)<br>Pill 3: `えびは だめです。` (*I can't eat shrimp.*) | Crisp thin off-white gutters; frosted translucent pills anchored at lower third of each panel. |
| **Slide 3: `L08_slide3_roleplay`** (`SLIDE_ROLEPLAY`) | 2x2 film-still grid (16:9) | **P1 (TL)**: Staff gently explaining the set meal beside the window table; Traveler politely signaling to slow down.<br>**P2 (TR)**: Staff leaning in gently with a patient smile to clarify the ingredient clearly.<br>**P3 (BL)**: Traveler calmly explaining their nut allergy and asking to leave it out.<br>**P4 (BR)**: Staff nodding warmly in reassurance; Traveler smiling in genuine relief. | P1: `こちらは えびの スープです。` / `すみません。もういちど おねがいします。`<br>P2: `ゆっくり おねがいします。` / `えびの スープです。`<br>P3: `あ、えびは だめです。`<br>P4: `わかりました！ だいじょうぶです。` | Thin off-white gutters; understated editorial speech bubbles placed away from faces. |
| **Slide 4: `L08_slide4_challenge`** (`SLIDE_CHALLENGE`) | Direct 1st-person POV (16:9) | Patient Japanese cafe/shokudo staff looking warmly straight into the camera beside the window table, ready to listen carefully (grounded in L08 Mission 1: asking someone to speak again slowly). | Card Header: `MISSION 08`<br>Visual cues ONLY: minimalist circular repeat-arrow icon + gentle slow-wave/speech icon (**NO full answer sentence**) | Compact frosted-glass card in **upper-left** negative space; model answer (`もういちど おねがいします。ゆっくり おねがいします。`) omitted. |

### 3. 20-Second 2-Cut POV Video Timecode (L08)

| Cut & Timecode | Visual Blocking (Camera & Actor) | Native Lip-Synced Video Audio & Room Tone (AAC Preserved) |
| :--- | :--- | :--- |
| **Cut 1** `00:00–00:03` | Starting from `tabi_l08_pov_poster.jpg` + `TABI_Plus_L08_Storyboard_20s.jpg` at eye-level seated POV beside the sunlit Kyoto window table, the Japanese staff member gestures gently toward the closed menu and speaks a natural-paced explanation in Japanese. | `00:00.4–00:02.8`: Native lip-synced staff explanation (`こちらは えびの スープです。`). |
| **Cut 1** `00:03–00:08` | **5s Silent Student Beat**: Staff remains completely silent, holding calm, patient, reassuring eye contact with natural blinking and a gentle attentive nod while waiting for the learner to ask them to slow down or state an allergy. | `00:03.0–00:08.0`: **Silent window (5.0s)** — learner speaks Mission 1 (`もういちど おねがいします。ゆっくり おねがいします。`) or Mission 2 (`えびは だめです。`). |
| **Cut 1** `00:08–00:10` | Staff nods warmly and reassuringly, slightly softening their posture and leaning in gently to speak more slowly, holding this calm transition pose steadily at `00:10.0`. | `00:08.2–00:09.6`: Reassuring nod beat (`はい！`). |
| **Cut 2** `00:10–00:13` *(0–3s)* | Seamless last-frame continuation with zero jump cut: staff speaks slowly and clearly in gentle natural Japanese with a calm, reassuring expression. | `00:10.2–00:12.8`: Native lip-synced slow, clear staff clarification (`えびの スープです。`). |
| **Cut 2** `00:13–00:18` *(3–8s)* | Staff maintains unbroken direct camera-lens eye contact during a warm, patient silent listening beat for the learner's allergy request (`あ、えびは だめです。`), then nods decisively in reassurance. | `00:13.0–00:17.8`: Student allergy turn (Mission 2 `えびは だめです。`) + staff reassurance (`わかりました！ だいじょうぶです。`). |
| **Cut 2** `00:18–00:20` *(8–10s)* | Staff gives a kind, reassuring smile and a gentle polite Japanese bow to close the interaction naturally. | `00:18.0–00:19.8`: Warm closing beat (`だいじょうぶです！`). |

### 4. Ready-to-Run Prompts (L08)

#### `KEYFRAME_CLEAN` (`L08_keyframe_clean.png` | `16:9` | Image Refs: None)
```text
Editorial live-action photograph in the style of Casa BRUTUS and Kinfolk magazine, 16:9 widescreen composition.
Setting: A tranquil Kyoto neighborhood cafe and dining room (shokudo) by a timber-framed window in the early afternoon — pale oak dining table in the foreground, soft translucent linen curtain diffusing warm daylight, woven wood chair and pale plaster interior wall softly blurred in the background.
Subject: A real Japanese cafe staff member (early 30s) standing calmly beside the sunlit window table slightly right-of-center, wearing a neat warm-beige linen apron over a crisp white cotton shirt with zero logos and zero name badge. Kind, patient, reassuring expression, attentive posture, maintaining unbroken direct eye contact straight into the camera lens at seated eye level.
Props & environment details: On the clean pale-oak table rest a matte stoneware teacup with warm roasted tea on a small wooden coaster and a closed textured linen-bound menu with zero visible text.
Lighting & color: Soft, gentle early-afternoon natural Japanese daylight filtering through sheer linen curtains, natural skin tones, warm oak, soft cream, beige linen, and muted stoneware tones.
Camera: 35mm cinema lens, f/2.0 shallow depth of field, seated eye-level natural framing, subtle film grain. Clean open sunlit plaster-wall and sheer-curtain negative space in the upper-left third of the frame.
Strict constraints: Photorealistic live-action photography only, real human appearance, no anime or illustration style. Mandatory Rule #16 eye contact: subject MUST maintain unbroken direct eye contact straight into the camera lens (NO sideways glance, NO looking away from the camera, NO looking at off-screen staff). ZERO text, ZERO menu writing, ZERO wall signs, ZERO logos, ZERO typography, ZERO UI overlays, ZERO watermarks anywhere in the image.
```

#### `VIDEO_CUT_1` (`L08_cut1_raw.mp4` | `0–10s` | Image Refs: `["tabi_l08_pov_poster.jpg", "TABI_Plus_L08_Storyboard_20s.jpg"]` — `[POV_POSTER_1M, STORYBOARD_6FRAME_20S]`)
```text
First-person POV live-action video continuing from the referenced 1m bust-up POV poster (tabi_l08_pov_poster.jpg) and 6-frame 20s storyboard (TABI_Plus_L08_Storyboard_20s.jpg) (framed tight at chest-up bust-up: medium close-up, 50mm lens, 1m face-to-face conversational distance, centered seated eye-level — never a distant wide shot), 16:9 widescreen, subtle natural handheld micro-movement.
Setting & lighting: Tranquil Kyoto neighborhood dining cafe by a sunlit timber window in soft early-afternoon natural daylight, pale oak table with ceramic teacup and closed textured linen menu in the foreground.
Subject: The exact same real Japanese dining cafe staff member from tabi_l08_pov_poster.jpg (early 30s, warm-beige linen apron over crisp white cotton shirt, zero logos, zero name badge), photorealistic live-action footage, maintaining unbroken direct eye contact straight into the camera lens for the entire shot.
Second-by-second blocking:
- 0–3s: The staff member looks kindly into the camera lens, gestures gently toward the closed menu on the oak table, and speaks a brief, polite explanation in natural Japanese.
- 3–8s: Silent listening beat — the staff member remains completely silent, holding patient, reassuring eye contact with natural blinking and a gentle attentive expression while waiting for the viewer to respond.
- 8–10s: The staff member nods warmly in reassurance and leans in just slightly with a calm, unhurried expression to clarify slowly, holding this steady transition posture through second 10.
Strict constraints: Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during greeting, during the 3–8s silent listening beat, and during the nod/response/gesture) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```

#### `VIDEO_CUT_2` (`L08_cut2_raw.mp4` | `10–20s` | Refs: `["L08_cut1_lastframe.png"]` or `video_references: ["L08_cut1_raw.mp4"]`)
```text
Seamless direct continuation from the exact final frame of Cut 1 (identical real Japanese dining cafe staff member, warm-beige linen apron, white cotton shirt, sunlit Kyoto oak window table, ceramic teacup, soft afternoon daylight, seated eye-level camera angle, and shallow depth of field — zero jump cut, zero wardrobe or lighting shift), 16:9 widescreen, medium close-up (bust-up), 50mm lens, 1m face-to-face conversational distance, centered eye-level POV.
Second-by-second blocking:
- 0–3s (timeline 10–13s): Continuing smoothly from the calm, attentive posture at the end of Cut 1, the staff member speaks slowly and clearly in gentle natural Japanese with a reassuring smile.
- 3–8s (timeline 13–18s): The staff member holds a patient, supportive silent listening beat for the viewer's follow-up request, then nods warmly and decisively in reassurance.
- 8–10s (timeline 18–20s): The staff member offers a kind, reassuring smile and a gentle polite Japanese bow to close the interaction naturally.
Strict constraints: Maintain 100% visual continuity with Cut 1's last frame. Real Japanese human, photorealistic live-action only. MANDATORY Rule #16 eye contact & framing: maintain unbroken direct eye contact straight into the camera lens for the ENTIRE shot (during speaking, during the silent listening beat, and during the nod/response) — NEVER look sideways, NEVER look away from the camera, NEVER look at off-screen staff; hold tight chest-up bust-up framing (medium close-up, 50mm lens, 1m face-to-face conversational distance, centered eye-level). Speak ONLY natural Japanese during speaking beats — ZERO English speech, ZERO foreign words. ZERO on-screen text, ZERO subtitles, ZERO logos, ZERO UI overlays.
```
