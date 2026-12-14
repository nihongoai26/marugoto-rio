# AUTONOMOUS_GOAL.md — TABI+（旅の日本語）L02–L08 Complete Course Autonomous Loop

- **Objective**: `TABI+（旅の日本語）` 残り全7課（`L02 ホテル` 〜 `L08 おねがい・トラブル`）および全8課統合ハブ（`tabi.html`）を、確定済み `L01` と同一品質基準（Rules #1–#17）で自律制作・実機検品し、Studio Hub → Atelier（`prj_tabi_plus`）と Google Slides（Romaji版・かな版）へ完全同期したうえで PR（`auto/tabi-plus-l02-l08` → `main`）を作成する。
- **Mode**: `dev`
- **Branch**: `auto/tabi-plus-l02-l08` → `main`
- **North Star**: `italki 初級・旅行者レッスンへ即投入できる完成パッケージ数（N4混入ゼロ・別音声当てゼロ・スマホ/PCエラーゼロ）`
- **Refill Sources**:
  - `docs/PRODUCTION_RULES.md`（Rules #1–#17）
  - `docs/tabi_plus/L1_SCRIPTS_L01_L08.md`（真のA1確定テキスト原本 SSOT）
  - `docs/tabi_plus/L02_L08_STORYBOARDS_AND_PROMPTS.md` & `docs/tabi_plus/PROMPT_TEMPLATES.md`
  - Studio Hub → Atelier（`prj_tabi_plus`）内の `修正メモ` コメント
  - Google Drive `TABI_Plus` フォルダ（ID: `1c-bK0c-QWoR90rrf0q98iqoq_DxDu0b2`）
- **Auto-Refill**: `OFF`
- **Status**: `IN_PROGRESS`
- **Consecutive Errors**: `0 / 3`

## Hard Guardrails（絶対厳守）

1. **真のA1厳守＆2表記セット（Rule #15）**:
   - `L1_SCRIPTS_L01_L08.md` の確定セリフを一字一句そのまま使う（N4/A2文法・て形・`〜たいんですが`・`〜てもいいですか` 等の混入ゼロ）。
   - 各課必ず同じ文字ゼロ基準フレーム（`KEYFRAME_CLEAN`）から **Google Slides「Romaji Edition（ABCメイン＋小さくかな）」4枚** と **「Kana Edition（かなのみ）」4枚** の2デッキを作成し、Drive `TABI_Plus`（`1c-bK0c-QWoR90rrf0q98iqoq_DxDu0b2`）へ格納する（白テキストボックス後乗せ禁止・全面16:9 Nano Banana 画像のみ）。
2. **POV動画のリアリティ＆生きた5秒待ち＋レベル別可変再生（Rule #16）**:
   - POV用基準カットは **1mバストアップ（50mm相当・胸上・目線高さ）＋常時カメラレンズ直視＋ソフトボケ背景の自然な通行人/客/店員（無人空間禁止）** で生成する。
   - **音声剥がし（`ffmpeg -an`）および別TTS音声の後当ては絶対禁止**。必ず動画モデル（Veo 3.1）が生成した本人のリップシンク日本語発話＋現場環境音（AACトラック `loudnorm` 正規化）をそのまま使う。
   - 動画タイムラインは **`0.0〜2.5s` 一息の自然な声かけ（間延び禁止） → `2.5〜8.0s` 5秒以上の生きた無音リスニング区間（カメラ目線・まばたき・背景の動き・環境音のみ・余計な発話ゼロ）** とし、採用前に必ず Whisper / 音声タイムスタンプ検品を通す（NGテイクは再生成して検品PASSしたものだけ採用）。
   - Webプレイヤー（`tabi-l0X.html`）は最新の `tabi-l01.html` をテンプレートにし、5秒の無音リスニング区間の `playbackRate` をレベル別（**`入門 · 8s` / `初級 · 5s` / `実践 · 3s`**）に滑らかに伸縮させる（フリーズ静止画化させない）。
3. **実験プレビュー＆衛生ルール（Rule #17 & Hygiene）**:
   - 各課の `tabi-l0X.html` と全メディア（ポスターJPG・音声付きMP4・ネイティブMP3 10本）は必ず **Studio Hub → Atelier（`prj_tabi_plus`）** に `kind: "web"` 試作として同期し、PC（1440×900）＆スマホ（390×844）Headless Chrome で HTTP 200・コンソールエラー 0・横スクロール 0 を実測検証してから `[x]` にする。
   - 個人名（`Rio` / `りお` / `Ryota` / `リョウタ`）混入ゼロ、生 `*.run.app` URL・シークレットパス出力ゼロ、`main` への直接プッシュ禁止、外部SNS投稿/課金/破壊的削除禁止、長期メモリ自動保存禁止。

## Goal Checklist

- [x] **Baseline — L01 空港・バス（完成基準モデル）**: Romaji/かな Google Slides 2種 + ネイティブMP3 10本 + 本人リップシンク＆5秒生きた無音待ち POV 動画 + レベル別可変プレイヤー (`tabi-l01.html`) + Studio Hub → Atelier (`work_wk_7e117888ae`) `[Verified: Deploy & /health]`
- [ ] **Batch 1 — L02 ホテル（チェックイン＆荷物）完全パッケージ**: `main` の最新 `tabi-l01.html`（レベル別 `8s/5s/3s` 可変プレイヤー）を `auto/tabi-plus-l02-l08` に取り込み、`L02` の文字ゼロ基準カット＋1mバストアップ通行人ありPOVポスター → Google Slides 2種（Romaji版・かな版）→ ネイティブMP3 10本（`assets/audio/tabi_l02/`）→ Whisper検品PASSの本人リップシンクPOV動画（`assets/video/tabi_l02_pov.mp4`）→ `tabi-l02.html` → Studio Hub → Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 2 — L03 コンビニ（袋・あたため・カード会計）完全パッケージ**: `L03` 基準カット＋1mバストアップ客/店員背景ありPOVポスター → Google Slides 2種（Romaji版・かな版）→ ネイティブMP3 10本（`assets/audio/tabi_l03/`）→ Whisper検品PASS本人リップシンクPOV動画（`assets/video/tabi_l03_pov.mp4`）→ `tabi-l03.html` → Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 3 — L04 カフェ（注文・店内/持ち帰り・サイズ）完全パッケージ**: `L04` 基準カット＋1mバストアップ店内背景ありPOVポスター → Google Slides 2種（Romaji版・かな版）→ ネイティブMP3 10本（`assets/audio/tabi_l04/`）→ Whisper検品PASS本人リップシンクPOV動画（`assets/video/tabi_l04_pov.mp4`）→ `tabi-l04.html` → Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 4 — L05 レストラン（人数・注文・お水・お会計）完全パッケージ**: `L05` 基準カット＋1mバストアップ店内活気背景ありPOVポスター → Google Slides 2種（Romaji版・かな版）→ ネイティブMP3 10本（`assets/audio/tabi_l05/`）→ Whisper検品PASS本人リップシンクPOV動画（`assets/video/tabi_l05_pov.mp4`）→ `tabi-l05.html` → Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 5 — L06 駅・みちあんない（場所・ここですか・歩いて5分）完全パッケージ**: `L06` 基準カット＋1mバストアップ駅コンコース通行人背景ありPOVポスター → Google Slides 2種（Romaji版・かな版）→ ネイティブMP3 10本（`assets/audio/tabi_l06/`）→ Whisper検品PASS本人リップシンクPOV動画（`assets/video/tabi_l06_pov.mp4`）→ `tabi-l06.html` → Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 6 — L07 ショッピング（いくら・Mサイズ・免税・これください）完全パッケージ**: `L07` 基準カット＋1mバストアップ店内背景ありPOVポスター → Google Slides 2種（Romaji版・かな版）→ ネイティブMP3 10本（`assets/audio/tabi_l07/`）→ Whisper検品PASS本人リップシンクPOV動画（`assets/video/tabi_l07_pov.mp4`）→ `tabi-l07.html` → Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 7 — L08 おねがい・トラブル（もう一度・ゆっくり・写真・アレルギー）完全パッケージ**: `L08` 基準カット＋1mバストアップ現場背景ありPOVポスター → Google Slides 2種（Romaji版・かな版）→ ネイティブMP3 10本（`assets/audio/tabi_l08/`）→ Whisper検品PASS本人リップシンクPOV動画（`assets/video/tabi_l08_pov.mp4`）→ `tabi-l08.html` → Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 8 — 全8課コースハブ（`tabi.html`）＆相互ナビ統合＋最終監査＆PR作成**: Casa BRUTUS調の全8課一覧ポータル `tabi.html`（各課 Web 試作への遷移＋講師用 Romaji/かな Google Slides 全16デッキ一覧）および `tabi-l01.html`〜`tabi-l08.html` 間の前後課ナビを実装し、Atelier（`prj_tabi_plus`）へ同期。全8課一斉監査（HTTP 200・AAC音声ストリーム存在・エラー0・N4混入0・個人名0）PASS後に `Status: IDLE` へ更新し、`auto/tabi-plus-l02-l08` → `main` の Pull Request を作成する

## Execution Log

- `2026-12-14`: Initialized `AUTONOMOUS_GOAL.md` on `auto/tabi-plus-l02-l08` after owner Grill-Me confirmation (`Mode: dev`, `North Star: italki 初級・旅行者レッスン即投入可能パッケージ数`, `Auto-Refill: OFF`).
