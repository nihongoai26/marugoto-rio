# AUTONOMOUS_GOAL.md — TABI+（旅の日本語）L02–L08 Complete Course Autonomous Loop

- **Objective**: `TABI+（旅の日本語）` 残り全7課（`L02 ホテル` 〜 `L08 おねがい・トラブル`）および全8課統合ハブ（`tabi.html`）を、**`docs/tabi_plus/DELIVERABLES_AND_SOP.md`（①〜⑨ 全9成果物パイプライン）** および Google Sheet **`00_TABI+_全成果物リスト＆制作SOP管理表`（ID: `1n7o4zMoNN0KDqnZKYvRzKcmf7LhJV046Jab0712BF4k`）** の厳守順序どおりに自律制作・機械検品（`scripts/verify_tabi_sop.py`）・実機検品し、Studio Hub → Atelier（`prj_tabi_plus`）と Google Slides（Romaji版・かな版）へ完全同期したうえで PR（`auto/tabi-plus-l02-l08` → `main`）を作成する。
- **Mode**: `dev`
- **Branch**: `auto/tabi-plus-l02-l08` → `main`
- **North Star**: `italki 初級・旅行者レッスンへ即投入できる完成パッケージ数（①〜⑨順序省略ゼロ・N4混入ゼロ・別音声当てゼロ・スマホ/PCエラーゼロ）`
- **Refill Sources**:
  - `docs/tabi_plus/DELIVERABLES_AND_SOP.md`（**①〜⑨ 全9成果物リスト＆標準制作レシピ Master SOP**）
  - Google Sheet **`00_TABI+_全成果物リスト＆制作SOP管理表`**（ID: `1n7o4zMoNN0KDqnZKYvRzKcmf7LhJV046Jab0712BF4k` / Tab 1: 標準SOP定義・Tab 2: `02_全8課_進捗と保管先一覧`）
  - `scripts/verify_tabi_sop.py`（①〜⑨ SOP ハードゲート自動検証スクリプト）
  - `docs/PRODUCTION_RULES.md`（Rules #1–#17）
  - `docs/tabi_plus/L0_CURRICULUM.md` & `docs/tabi_plus/L1_SCRIPTS_L01_L08.md`（真のA1確定テキスト原本 SSOT）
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

1. **①〜⑨ 全9成果物SOPの順序厳守＆台帳同期（`docs/tabi_plus/DELIVERABLES_AND_SOP.md` ＆ Sheet `1n7o4zMoNN0KDqnZKYvRzKcmf7LhJV046Jab0712BF4k`）**:
   - 上流の ①台本SSOT（`L1_SCRIPTS_L01_L08.md`）および ②6コマ20秒画像絵コンテ（`TABI_Plus_L0X_Storyboard_20s.jpg`）が確定済みであることを前提に、各バッチでは必ず **③文字ゼロ基準カット（35mm引き画・スライド母材） → ④1mバストアップPOV開始画（`assets/img/tabi_l0x_pov_poster.jpg`・50mm動画母材） → ⑤Google Slides Romaji版4枚組 → ⑥Google Slides かな版4枚組 → ⑦ネイティブ音声MP3×10（`assets/audio/tabi_l0x/`） → ⑧約20秒・2往復シームレス実写POV動画（`assets/video/tabi_l0x_pov.mp4`） → ⑨自習Webページ（`tabi-l0x.html`）＆ Atelier（`prj_tabi_plus`）同期** を**順序省略なしで直列に完遂**する。
   - 同じ ③文字ゼロ基準カット（`KEYFRAME_CLEAN`）から **⑤ Google Slides「Romaji Edition（ABCメイン＋小さくかな）」4枚** と **⑥「Kana Edition（かなのみ）」4枚** の2デッキを作成し、Drive `TABI_Plus`（`1c-bK0c-QWoR90rrf0q98iqoq_DxDu0b2`）へ格納する（白テキストボックス後乗せ禁止）。
2. **④ 1m POVポスター起点＋20秒・2カット（2往復）シームレスPOV動画＋レベル別可変再生（Rule #16）**:
   - **35mm引き画の `KEYFRAME_CLEAN` を Veo 3.1 に直接渡すことは厳禁**。`VIDEO_CUT_1` の `image_references` には必ず **④ `tabi_l0x_pov_poster.jpg` と ② `TABI_Plus_L0X_Storyboard_20s.jpg`（`[POV_POSTER_1M, STORYBOARD_6FRAME_20S]`）** を渡す。
   - **10秒1往復の短縮版は厳禁**。必ず6コマ画像絵コンテどおり **Cut 1（声かけ → `YOUR TURN 1` 5秒生きた無音待ち） → 最終フレーム切り出し（`ffmpeg -sseof`） → Cut 2（返答 → `YOUR TURN 2` 5秒生きた無音待ち → 締め発話）** をシームレス結合した **16〜22秒（最低 `>= 15.5s`）・2往復の実写POV動画** を生成する。
   - 1mバストアップ・常時カメラ目線・背景の自然な通行人/客の動き必須。
   - **音声剥がし（`ffmpeg -an`）および別TTS音声の後当ては絶対禁止**。必ず動画モデル（Veo 3.1）の本人のリップシンク日本語発話＋現場環境音（AACトラック `-16 LUFS` 正規化）を保持し、Whisper / 音声タイムスタンプ検品を通ったテイクのみ採用する。
   - Webプレイヤー（`tabi-l0x.html`）は最新の2往復対応 `tabi-l01.html` をテンプレートにし、Turn 1 / Turn 2 両方の無音リスニング区間をレベル別（**`入門 · 8s` / `初級 · 5s` / `実践 · 3s`**）に非フリーズで滑らかに伸縮させる。
3. **機械SOPゲート（`scripts/verify_tabi_sop.py`）＋台帳Tab 2同期＋実験プレビュー衛生ルール（Rule #17 & Hygiene）**:
   - 各バッチで `[x]` を付ける前に、必ず **`python3 scripts/verify_tabi_sop.py --lesson L0X` を実行して `SOP GATE PASSED: 0 violations.`（終了コード `0`）** を確認し、あわせて PC（1440×900）＆スマホ（390×844）Headless Chrome で HTTP 200・エラー 0・横スクロール 0 を実測検証する。
   - 各バッチ完了時は `AUTONOMOUS_GOAL.md` の更新と同時に、必ず Google Sheet **`00_TABI+_全成果物リスト＆制作SOP管理表`（`1n7o4zMoNN0KDqnZKYvRzKcmf7LhJV046Jab0712BF4k`）の Tab 2（`02_全8課_進捗と保管先一覧`）** の該当課ステータス・Drive ID / パスを更新する。
   - オーナー個人名の露出禁止（混入ゼロ）、クラウド実行基盤の生URL・シークレットパス出力禁止、`main` への直接プッシュ禁止、外部公開/課金/破壊的削除禁止、長期メモリ自動保存禁止。

## Goal Checklist

- [x] **Upstream Layer 1.5 — L01〜L08 全8課 20秒2カット6コマ画像絵コンテ作成＆Drive保存**: 全8枚（`TABI_Plus_L01_Storyboard_20s.jpg` 〜 `L08`）生成・保存完了 `[Verified: Live Drive artifacts]`
- [ ] **Batch 1 — L02 ホテル（チェックイン＆荷物）①〜⑨完全パッケージ**: (a) 絵コンテ `14wc0NQZRzTv-OGQLkuREtQRRyzkd7Vnf` 準拠で **③→⑨を順序省略なしで実行**（③文字ゼロ基準画 → ④1m POV開始画 `assets/img/tabi_l02_pov_poster.jpg` → ⑤Slides Romaji版4枚 → ⑥Slides かな版4枚 → ⑦ネイティブMP3 10本 → ⑧④＋②参照・Whisper検品PASSの16〜22秒2往復リップシンクPOV動画 `assets/video/tabi_l02_pov.mp4` → ⑨`tabi-l02.html` `入門/初級/実践 8s/5s/3s` ＆ Atelier `prj_tabi_plus` 同期・PC/スマホ実測検証） / (b) `[x]` 前に **`python3 scripts/verify_tabi_sop.py --lesson L02` で `0 violations` 合格必須** / (c) **`1n7o4zMoNN0KDqnZKYvRzKcmf7LhJV046Jab0712BF4k` の Tab 2（`02_全8課_進捗と保管先一覧`）と `AUTONOMOUS_GOAL.md` を同時更新**
- [ ] **Batch 2 — L03 コンビニ（あたため・袋・カード会計）①〜⑨完全パッケージ**: (a) 絵コンテ `1XMDekK31MxO9FpbMeTkVCfbcheGYWc9B` 準拠で **③→⑨を順序省略なしで実行**（③文字ゼロ基準画 → ④1m POV開始画 `assets/img/tabi_l03_pov_poster.jpg` → ⑤Slides Romaji版4枚 → ⑥Slides かな版4枚 → ⑦ネイティブMP3 10本 → ⑧④＋②参照・Whisper検品PASSの16〜22秒2往復リップシンクPOV動画 `assets/video/tabi_l03_pov.mp4` → ⑨`tabi-l03.html` `入門/初級/実践 8s/5s/3s` ＆ Atelier `prj_tabi_plus` 同期・PC/スマホ実測検証） / (b) `[x]` 前に **`python3 scripts/verify_tabi_sop.py --lesson L03` で `0 violations` 合格必須** / (c) **`1n7o4zMoNN0KDqnZKYvRzKcmf7LhJV046Jab0712BF4k` の Tab 2（`02_全8課_進捗と保管先一覧`）と `AUTONOMOUS_GOAL.md` を同時更新**
- [ ] **Batch 3 — L04 カフェ（注文・店内/持ち帰り・サイズ）①〜⑨完全パッケージ**: (a) 絵コンテ `1Xz_dROwcSA3GFsIqS2BKxkOBf9oEQGUU` 準拠で **③→⑨を順序省略なしで実行**（③文字ゼロ基準画 → ④1m POV開始画 `assets/img/tabi_l04_pov_poster.jpg` → ⑤Slides Romaji版4枚 → ⑥Slides かな版4枚 → ⑦ネイティブMP3 10本 → ⑧④＋②参照・Whisper検品PASSの16〜22秒2往復リップシンクPOV動画 `assets/video/tabi_l04_pov.mp4` → ⑨`tabi-l04.html` `入門/初級/実践 8s/5s/3s` ＆ Atelier `prj_tabi_plus` 同期・PC/スマホ実測検証） / (b) `[x]` 前に **`python3 scripts/verify_tabi_sop.py --lesson L04` で `0 violations` 合格必須** / (c) **`1n7o4zMoNN0KDqnZKYvRzKcmf7LhJV046Jab0712BF4k` の Tab 2（`02_全8課_進捗と保管先一覧`）と `AUTONOMOUS_GOAL.md` を同時更新**
- [ ] **Batch 4 — L05 レストラン（人数・注文・お会計）①〜⑨完全パッケージ**: (a) 絵コンテ `1DeQ9-DnBuiQxC5M8voEXaFBJ3OXAuDDK` 準拠で **③→⑨を順序省略なしで実行**（③文字ゼロ基準画 → ④1m POV開始画 `assets/img/tabi_l05_pov_poster.jpg` → ⑤Slides Romaji版4枚 → ⑥Slides かな版4枚 → ⑦ネイティブMP3 10本 → ⑧④＋②参照・Whisper検品PASSの16〜22秒2往復リップシンクPOV動画 `assets/video/tabi_l05_pov.mp4` → ⑨`tabi-l05.html` `入門/初級/実践 8s/5s/3s` ＆ Atelier `prj_tabi_plus` 同期・PC/スマホ実測検証） / (b) `[x]` 前に **`python3 scripts/verify_tabi_sop.py --lesson L05` で `0 violations` 合格必須** / (c) **`1n7o4zMoNN0KDqnZKYvRzKcmf7LhJV046Jab0712BF4k` の Tab 2（`02_全8課_進捗と保管先一覧`）と `AUTONOMOUS_GOAL.md` を同時更新**
- [ ] **Batch 5 — L06 駅・みちあんない（場所・歩いて5分・確認）①〜⑨完全パッケージ**: (a) 絵コンテ `1qy3Rar2wjW4WVLkNxu_YA3XG33PoRD8v` 準拠で **③→⑨を順序省略なしで実行**（③文字ゼロ基準画 → ④1m POV開始画 `assets/img/tabi_l06_pov_poster.jpg` → ⑤Slides Romaji版4枚 → ⑥Slides かな版4枚 → ⑦ネイティブMP3 10本 → ⑧④＋②参照・Whisper検品PASSの16〜22秒2往復リップシンクPOV動画 `assets/video/tabi_l06_pov.mp4` → ⑨`tabi-l06.html` `入門/初級/実践 8s/5s/3s` ＆ Atelier `prj_tabi_plus` 同期・PC/スマホ実測検証） / (b) `[x]` 前に **`python3 scripts/verify_tabi_sop.py --lesson L06` で `0 violations` 合格必須** / (c) **`1n7o4zMoNN0KDqnZKYvRzKcmf7LhJV046Jab0712BF4k` の Tab 2（`02_全8課_進捗と保管先一覧`）と `AUTONOMOUS_GOAL.md` を同時更新**
- [ ] **Batch 6 — L07 ショッピング（値段・サイズ・免税・購入）①〜⑨完全パッケージ**: (a) 絵コンテ `1MIoxWvCj-RpJZNO3GsMPH3CX4SOPmer4` 準拠で **③→⑨を順序省略なしで実行**（③文字ゼロ基準画 → ④1m POV開始画 `assets/img/tabi_l07_pov_poster.jpg` → ⑤Slides Romaji版4枚 → ⑥Slides かな版4枚 → ⑦ネイティブMP3 10本 → ⑧④＋②参照・Whisper検品PASSの16〜22秒2往復リップシンクPOV動画 `assets/video/tabi_l07_pov.mp4` → ⑨`tabi-l07.html` `入門/初級/実践 8s/5s/3s` ＆ Atelier `prj_tabi_plus` 同期・PC/スマホ実測検証） / (b) `[x]` 前に **`python3 scripts/verify_tabi_sop.py --lesson L07` で `0 violations` 合格必須** / (c) **`1n7o4zMoNN0KDqnZKYvRzKcmf7LhJV046Jab0712BF4k` の Tab 2（`02_全8課_進捗と保管先一覧`）と `AUTONOMOUS_GOAL.md` を同時更新**
- [ ] **Batch 7 — L08 おねがい・トラブル（ゆっくり聞き返し・えびアレルギー）①〜⑨完全パッケージ**: (a) 絵コンテ `1Twjzyhzfouj4r3Rs3JF1BCaJLtb5UwEJ` 準拠で **③→⑨を順序省略なしで実行**（③文字ゼロ基準画 → ④1m POV開始画 `assets/img/tabi_l08_pov_poster.jpg` → ⑤Slides Romaji版4枚 → ⑥Slides かな版4枚 → ⑦ネイティブMP3 10本 → ⑧④＋②参照・Whisper検品PASSの16〜22秒2往復リップシンクPOV動画 `assets/video/tabi_l08_pov.mp4` → ⑨`tabi-l08.html` `入門/初級/実践 8s/5s/3s` ＆ Atelier `prj_tabi_plus` 同期・PC/スマホ実測検証） / (b) `[x]` 前に **`python3 scripts/verify_tabi_sop.py --lesson L08` で `0 violations` 合格必須** / (c) **`1n7o4zMoNN0KDqnZKYvRzKcmf7LhJV046Jab0712BF4k` の Tab 2（`02_全8課_進捗と保管先一覧`）と `AUTONOMOUS_GOAL.md` を同時更新**
- [ ] **Batch 8 — 全8課コースハブ（`tabi.html`）＆相互ナビ統合＋全課SOP最終監査＆PR作成**: (a) 全8課の ③→⑨ 全成果物揃いを前提に、Casa BRUTUS調の全8課一覧ポータル `tabi.html`（各課 Web 試作への遷移＋講師用 Romaji/かな Google Slides 全16デッキ＆画像絵コンテ全8枚一覧）および `tabi-l01.html`〜`tabi-l08.html` 間の前後課ナビを実装し、Atelier（`prj_tabi_plus`）へ同期・PC/スマホ実測検証 / (b) `[x]` 前に **`python3 scripts/verify_tabi_sop.py --check-upstream` および `L01`〜`L08` 全課の `python3 scripts/verify_tabi_sop.py --lesson L0X`（`0 violations`）合格必須** / (c) **`1n7o4zMoNN0KDqnZKYvRzKcmf7LhJV046Jab0712BF4k` の Tab 2（`02_全8課_進捗と保管先一覧`）全73成果物ステータスと `AUTONOMOUS_GOAL.md`（`Status: IDLE`）を同時更新**し、`auto/tabi-plus-l02-l08` → `main` の Pull Request を作成する

## Execution Log

- `2026-12-14`: Generated and archived all 8 visual 6-frame 20s 2-cut storyboards (`L01`–`L08`) in Google Drive `TABI_Plus` (`1c-bK0c-QWoR90rrf0q98iqoq_DxDu0b2`) and locked 2-cut ~20s 2-turn POV video requirement across all batches.
- `2026-12-14`: Enforced `docs/tabi_plus/DELIVERABLES_AND_SOP.md` & Master Sheet `1n7o4zMoNN0KDqnZKYvRzKcmf7LhJV046Jab0712BF4k` with executable validator `scripts/verify_tabi_sop.py` across `Batch 1`–`Batch 8`.
