# AUTONOMOUS_GOAL.md — TABI+（旅の日本語）L02–L08 Complete Course Autonomous Loop

- **Objective**: `TABI+（旅の日本語）` 残り全7課（`L02 ホテル` 〜 `L08 おねがい・トラブル`）および全8課統合ハブ（`tabi.html`）を、確定済み `L01〜L08 画像絵コンテ（20秒2カット・2往復POV）` と同一品質基準（Rules #1–#17）で自律制作・実機検品し、Studio Hub → Atelier（`prj_tabi_plus`）と Google Slides（Romaji版・かな版）へ完全同期したうえで PR（`auto/tabi-plus-l02-l08` → `main`）を作成する。
- **Mode**: `dev`
- **Branch**: `auto/tabi-plus-l02-l08` → `main`
- **North Star**: `italki 初級・旅行者レッスンへ即投入できる完成パッケージ数（N4混入ゼロ・別音声当てゼロ・スマホ/PCエラーゼロ）`
- **Refill Sources**:
  - `docs/PRODUCTION_RULES.md`（Rules #1–#17）
  - `docs/tabi_plus/L1_SCRIPTS_L01_L08.md`（真のA1確定テキスト原本 SSOT）
  - `docs/tabi_plus/L02_L08_STORYBOARDS_AND_PROMPTS.md` & `docs/tabi_plus/PROMPT_TEMPLATES.md`
  - **確定済み L01〜L08 20秒2カット画像絵コンテ（Google Drive `TABI_Plus` `1c-bK0c-QWoR90rrf0q98iqoq_DxDu0b2` 格納済）**:
    - `L01` 空港・バス: `1IgM3OjdyQWtd7kGDPVUSui12jhDi2HhT` (`TABI_Plus_L01_Storyboard_20s.jpg`)
    - `L02` ホテル: `14wc0NQZRzTv-OGQLkuREtQRRyzkd7Vnf` (`TABI_Plus_L02_Storyboard_20s.jpg`)
    - `L03` コンビニ: `1XMDekK31MxO9FpbMeTkVCfbcheGYWc9B` (`TABI_Plus_L03_Storyboard_20s.jpg`)
    - `L04` カフェ: `1Xz_dROwcSA3GFsIqS2BKxkOBf9oEQGUU` (`TABI_Plus_L04_Storyboard_20s.jpg`)
    - `L05` レストラン: `1DeQ9-DnBuiQxC5M8voEXaFBJ3OXAuDDK` (`TABI_Plus_L05_Storyboard_20s.jpg`)
    - `L06` 駅・みちあんない: `1qy3Rar2wjW4WVLkNxu_YA3XG33PoRD8v` (`TABI_Plus_L06_Storyboard_20s.jpg`)
    - `L07` ショッピング: `1MIoxWvCj-RpJZNO3GsMPH3CX4SOPmer4` (`TABI_Plus_L07_Storyboard_20s.jpg`)
    - `L08` おねがい・トラブル: `1Twjzyhzfouj4r3Rs3JF1BCaJLtb5UwEJ` (`TABI_Plus_L08_Storyboard_20s.jpg`)
  - Studio Hub → Atelier（`prj_tabi_plus`）内の `修正メモ` コメント
- **Auto-Refill**: `OFF`
- **Status**: `IN_PROGRESS`
- **Consecutive Errors**: `0 / 3`

## Hard Guardrails（絶対厳守）

1. **上流確定ファースト＆画像絵コンテ準拠（Rules #13, #14, #15）**:
   - 各課の制作時は必ず上記の **確定済み 6コマ画像絵コンテ（`TABI_Plus_L0X_Storyboard_20s.jpg`）** と `L1_SCRIPTS_L01_L08.md` を参照し、キャスト・服装・空間・セリフ（真のA1・N4混入ゼロ）を完全一致させる。
   - 同じ文字ゼロ基準フレーム（`KEYFRAME_CLEAN`）から **Google Slides「Romaji Edition（ABCメイン＋小さくかな）」4枚** と **「Kana Edition（かなのみ）」4枚** の2デッキを作成し、Drive `TABI_Plus`（`1c-bK0c-QWoR90rrf0q98iqoq_DxDu0b2`）へ格納する（白テキストボックス後乗せ禁止）。
2. **20秒・2カット（2往復）シームレスPOV動画＋レベル別可変再生（Rule #16）**:
   - 10秒1往復の短縮版は禁止。必ず各課の6コマ画像絵コンテどおり **Cut 1（声かけ → `YOUR TURN 1` 5秒生きた無音待ち） → 最終フレーム切り出し（`ffmpeg -sseof`） → Cut 2（返答 → `YOUR TURN 2` 5秒生きた無音待ち → 締め発話）** をシームレス結合した **16〜22秒・2往復の実写POV動画** を生成する。
   - 1mバストアップ・常時カメラ目線・背景の自然な通行人/客の動き必須。
   - **音声剥がし（`ffmpeg -an`）および別TTS音声の後当ては絶対禁止**。必ず動画モデル（Veo 3.1）の本人のリップシンク日本語発話＋現場環境音（AACトラック `loudnorm` 正規化）を保持し、Whisper / 音声タイムスタンプ検品を通ったテイクのみ採用する。
   - Webプレイヤー（`tabi-l0X.html`）は最新の2往復対応 `tabi-l01.html` をテンプレートにし、Turn 1 / Turn 2 両方の無音リスニング区間をレベル別（**`入門 · 8s` / `初級 · 5s` / `実践 · 3s`**）に非フリーズで滑らかに伸縮させる。
3. **実験プレビュー＆衛生ルール（Rule #17 & Hygiene）**:
   - 各課の `tabi-l0X.html` と全メディアを **Studio Hub → Atelier（`prj_tabi_plus`）** に同期し、PC（1440×900）＆スマホ（390×844）Headless Chrome で HTTP 200・AAC音声存在・動画尺 `>= 16s`・エラー 0・横スクロール 0 を実測検証してから `[x]` にする。
   - 個人名（`Rio` / `りお` / `Ryota` / `リョウタ`）混入ゼロ、生 `*.run.app` URL・シークレットパス出力ゼロ、`main` への直接プッシュ禁止、外部公開/課金/破壊的削除禁止、長期メモリ自動保存禁止。

## Goal Checklist

- [x] **Upstream Layer 1.5 — L01〜L08 全8課 20秒2カット6コマ画像絵コンテ作成＆Drive保存**: 全8枚（`TABI_Plus_L01_Storyboard_20s.jpg` 〜 `L08`）生成・保存完了 `[Verified: Live Drive artifacts]`
- [ ] **Batch 1 — L02 ホテル（チェックイン＆荷物）20秒2往復完全パッケージ**: 画像絵コンテ `14wc0NQZRzTv-OGQLkuREtQRRyzkd7Vnf` 準拠で基準カット＋POVポスター → Google Slides 2種（Romaji/かな）→ ネイティブMP3 10本 → Whisper検品PASSの20秒2往復リップシンクPOV動画（`assets/video/tabi_l02_pov.mp4`）→ `tabi-l02.html`（`8s/5s/3s` 2往復可変）→ Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 2 — L03 コンビニ（あたため・袋・カード会計）20秒2往復完全パッケージ**: 画像絵コンテ `1XMDekK31MxO9FpbMeTkVCfbcheGYWc9B` 準拠で Google Slides 2種 → ネイティブMP3 10本 → Whisper検品PASSの20秒2往復リップシンクPOV動画（`assets/video/tabi_l03_pov.mp4`）→ `tabi-l03.html` → Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 3 — L04 カフェ（注文・店内/持ち帰り・サイズ）20秒2往復完全パッケージ**: 画像絵コンテ `1Xz_dROwcSA3GFsIqS2BKxkOBf9oEQGUU` 準拠で Google Slides 2種 → ネイティブMP3 10本 → Whisper検品PASSの20秒2往復リップシンクPOV動画（`assets/video/tabi_l04_pov.mp4`）→ `tabi-l04.html` → Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 4 — L05 レストラン（人数・注文・お会計）20秒2往復完全パッケージ**: 画像絵コンテ `1DeQ9-DnBuiQxC5M8voEXaFBJ3OXAuDDK` 準拠で Google Slides 2種 → ネイティブMP3 10本 → Whisper検品PASSの20秒2往復リップシンクPOV動画（`assets/video/tabi_l05_pov.mp4`）→ `tabi-l05.html` → Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 5 — L06 駅・みちあんない（場所・歩いて5分・確認）20秒2往復完全パッケージ**: 画像絵コンテ `1qy3Rar2wjW4WVLkNxu_YA3XG33PoRD8v` 準拠で Google Slides 2種 → ネイティブMP3 10本 → Whisper検品PASSの20秒2往復リップシンクPOV動画（`assets/video/tabi_l06_pov.mp4`）→ `tabi-l06.html` → Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 6 — L07 ショッピング（値段・サイズ・免税・購入）20秒2往復完全パッケージ**: 画像絵コンテ `1MIoxWvCj-RpJZNO3GsMPH3CX4SOPmer4` 準拠で Google Slides 2種 → ネイティブMP3 10本 → Whisper検品PASSの20秒2往復リップシンクPOV動画（`assets/video/tabi_l07_pov.mp4`）→ `tabi-l07.html` → Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 7 — L08 おねがい・トラブル（ゆっくり聞き返し・えびアレルギー）20秒2往復完全パッケージ**: 画像絵コンテ `1Twjzyhzfouj4r3Rs3JF1BCaJLtb5UwEJ` 準拠で Google Slides 2種 → ネイティブMP3 10本 → Whisper検品PASSの20秒2往復リップシンクPOV動画（`assets/video/tabi_l08_pov.mp4`）→ `tabi-l08.html` → Atelier（`prj_tabi_plus`）同期＆PC/スマホ実測検証
- [ ] **Batch 8 — 全8課コースハブ（`tabi.html`）＆相互ナビ統合＋最終監査＆PR作成**: Casa BRUTUS調の全8課一覧ポータル `tabi.html`（各課 Web 試作への遷移＋講師用 Romaji/かな Google Slides 全16デッキ＆画像絵コンテ全8枚一覧）および `tabi-l01.html`〜`tabi-l08.html` 間の前後課ナビを実装し、Atelier（`prj_tabi_plus`）へ同期。全8課一斉監査（HTTP 200・AAC音声存在・動画尺 `>= 16s`・エラー0・N4混入0・個人名0）PASS後に `Status: IDLE` へ更新し、`auto/tabi-plus-l02-l08` → `main` の Pull Request を作成する

## Execution Log

- `2026-12-14`: Generated and archived all 8 visual 6-frame 20s 2-cut storyboards (`L01`–`L08`) in Google Drive `TABI_Plus` (`1c-bK0c-QWoR90rrf0q98iqoq_DxDu0b2`) and locked 2-cut ~20s 2-turn POV video requirement across all batches.
