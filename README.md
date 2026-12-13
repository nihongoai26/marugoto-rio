# MARUGOTO+ 入門 A1

> **必読（制作・運用 恒久ルール）**: 本リポジトリで作業するすべての開発者・AIエージェントは、作業着手前に必ず [**`docs/PRODUCTION_RULES.md`**](docs/PRODUCTION_RULES.md) を確認し厳守してください。

オンライン日本語レッスン用の **まるごと+ 入門 A1（MARUGOTO+ Starter A1）** です。  
公開サイト URL: https://nihongoai26.github.io/marugoto-rio/

## ファイル構成

- `docs/PRODUCTION_RULES.md` — 制作・運用 恒久ルール（個人名禁止・実写POV動画・音声運用・実ブラウザスクショ確認ゲート等）
- `index.html` — 1サイト統合Webアプリ（7モジュール2段構成 / まるごとのことば MY LIST / Teacher Mode / Practice → Challenge / 外部JSONフェッチ＋内蔵フォールバック）
- `data/a1-course.json` — Topic 1（にほんご）〜 Topic 9（やすみのひ2）の全18課データ・イントロダクション5タブ・ひらがな/カタカナ・訂正フレーズ
- `README.md` — 本ドキュメント（編集・反映手順）

## 1分でサイト内容を更新する方法（`data/a1-course.json` だけ編集）

アプリ本体（`index.html`）を触らず、`data/a1-course.json` を書き換えて `main` ブランチへコミットするだけで、約1分後に GitHub Pages へ自動反映されます。

### 手順 A：GitHub Web 画面から直接編集する（最短）
1. リポジトリの [`data/a1-course.json`](data/a1-course.json) を開く
2. 右上の鉛筆アイコン（**Edit this file**）をクリック
3. セリフ・単語・文法・L6の動画URL（`videoSlot.url`）などを編集
4. **Commit changes...** → `main` ブランチへコミット
5. 約1分で `https://nihongoai26.github.io/marugoto-rio/` に反映されます

### 手順 B：サイト内の Teacher Mode から編集する（プレビュー確認付き）
1. 公開サイト右上の **🎓 Teacher Mode** をONにする
2. 下部の **インライン JSON 編集** で内容を編集し、**即時プレビュー反映** で動作を確認
3. **JSONをコピー**（または **a1-course.json 保存**）を押して、GitHub の `data/a1-course.json` に貼り付けてコミット

## L6 カフェ注文に実動画を連携する方法

`data/a1-course.json` 内の `"id": "L6"` → `"videoSlot"` → `"url"` に動画URLを入れるだけで実動画プレイヤーが表示されます。

```json
"videoSlot": {
  "enabled": true,
  "url": "https://youtu.be/YOUR_VIDEO_ID",
  "title": "L6 カフェ注文 実動画スロット",
  "cuePoints": [
    { "label": "0:00 入店・注文開始", "sec": 0 },
    { "label": "0:08 ホット / アイス確認", "sec": 8 }
  ]
}
```

- **対応URL**: YouTube (`youtu.be/...`, `youtube.com/watch?v=...`) / Google Drive 共有URL (`/file/d/.../view`) / 直接MP4 URL
