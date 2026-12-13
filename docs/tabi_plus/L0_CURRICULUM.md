# TABI+（旅の日本語）Layer 0 — Curriculum & 8-Lesson Map

## Course Overview

- **Course Title**: TABI+（旅の日本語）
- **Target Audience**: A1〜A1+ 訪日旅行者（初めて〜数回目の日本旅行者。ひらがな・漢字が読めなくても、その場で通じる実用的な日本語を話したい学習者）
- **Course Goal**: 空港到着からホテル、コンビニ、カフェ、レストラン、駅・道案内、買い物、トラブル対応まで、**訪日旅行の定番8シーンで「自分の力で質問・注文・お願いができる」**状態をつくる。教科書の硬い日本語ではなく、東京・京都などの現場で実際に飛び交う短く自然な口語に特化する。

---

## 5-Layer Content Pipeline（Rule #13 準拠）

すべての教材制作は上流から下流へ一方向で進める。**Layer 1（テキスト原本 SSOT）が確定するまで Layer 2 以降（画像・音声・スライド・HTML）を作らない。**

| Layer | Name | Role | Output / Location |
| :--- | :--- | :--- | :--- |
| **Layer 0** | **Curriculum（設計図）** | 対象者・ゴール・全8課マップ・共通フォーマット定義 | `docs/tabi_plus/L0_CURRICULUM.md`（本ファイル） |
| **Layer 1** | **Text SSOT（テキスト原本）** | 全8課の Can-do・リアル会話・生存フレーズ・入れ替えパターン・実践チャレンジ・Visual Anchor | `docs/tabi_plus/L1_SCRIPTS_L01_L08.md` |
| **Layer 2** | **Assets（素材）** | Layer 1 原本から一貫トーンで生成する静止画（Nano Banana）・ネイティブ音声（TTS / AI Studio）・実写 POV 動画 | Google Drive / Repo Assets |
| **Layer 3** | **Presentation（見せる器）** | ライブ授業や配布資料として即実戦投入できるスライド・ドキュメント | Google Slides / Google Docs |
| **Layer 4** | **Interactive Web（動かす器）** | 音声再生・速度切替・POV チャレンジ等が必要な課だけ展開する Web 教材 | 単一ファイル HTML / Web アプリ |

> **Selective Promotion Policy**: 全8課を機械的に Layer 4 へ展開する必要はない。Layer 1 原本を起点に、課ごとに最適な出力先（Layer 3 止め、または Layer 4 展開）を選ぶ。

---

## 8-Lesson Map

| Lesson | Scene | Core Expressions | Primary Can-do |
| :--- | :--- | :--- | :--- |
| **L01** | 空港・市内移動 | `〜は どこですか？` / `〜まで` | 空港で乗り場を聞き、目的地までの行き方や切符を確認できる |
| **L02** | ホテル | `〜を おねがいします` / `〜ても いいですか？` | チェックインし、荷物預かりや館内設備についてお願いできる |
| **L03** | コンビニ | `だいじょうぶです` / `〜で おねがいします` | レジの定番質問（温め・袋・支払い方法）に自然に答えられる |
| **L04** | カフェ | `〜を おねがいします` / `〜で` | ドリンクの温度・サイズ・店内／持ち帰りを自然に伝えられる |
| **L05** | レストラン | `〜人です` / `おすすめは？` / `おかいけい` | 人数を伝え、おすすめを聞いて注文し、お会計まで済ませられる |
| **L06** | 駅・道案内 | `〜に いきたいんですが` / `どのくらい？` | 行き先の出口・乗り方・所要時間を聞いて確認できる |
| **L07** | ショッピング | `〜は ありますか？` / `〜ても いいですか？` | サイズや在庫、試着、免税について聞いて買い物ができる |
| **L08** | お願い・トラブル | `もういちど` / `〜が だめです` | ゆっくり聞き返したり、アレルギーや困りごとを落ち着いて伝えられる |

---

## Standardized Lesson Blueprint（Layer 1 共通フォーマット）

各課は下流（Slides / Audio TTS / Video / Web）へ書き直しなしで流せるよう、以下の **5セクション＋Visual Continuity Anchor** で完全統一する。

1. **Can-do（1 line）**: その課で達成できる具体的な行動目標
2. **リアル会話（4–6 lines）**: `Speaker` / 自然な日本語 / かな（分かち書き） / ローマ字 / 自然な英語
3. **生存フレーズ3選**: 現場でそのまま使える超実用フレーズ3つ（日本語・ローマ字・英語・1行メモ）
4. **入れ替えパターン（1 core pattern only）**: 文法用語を使わないスロット公式＋具体例3つ
5. **実践チャレンジ（2 missions）**: スライド／POV 動画に起こせる状況キュー＋モデル回答
- **Visual Continuity Anchor**: Layer 2（Nano Banana / 動画）で人物・服装・光・空気感を統一するための1行ガイド

## Editorial & Hygiene Rules

- **Natural Spoken Japanese Only**: 東京・京都のリアルな現場で実際に使われる短く自然な表現のみ採用する。
- **Zero Personal Names**: テキスト・話者名・ビジュアル指定のどこにも個人名を含めない。
- **Downstream-Ready Formatting**: すべての会話行・重要フレーズにかな・ローマ字・自然な英語を併記し、Layer 2〜4 への転用時の手戻りをゼロにする。
