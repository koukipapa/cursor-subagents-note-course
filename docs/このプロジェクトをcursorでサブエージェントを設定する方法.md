# このプロジェクトを Cursor でサブエージェントを設定する方法

> **対象:** 中学生でも note の記事を見ながら再現できるように書いた手順書です。  
> **公式の英語ドキュメント:** [Agents Window subagents](https://docs.grok.com/build/agents-window/subagents)  
> **このリポジトリ:** 設定例がそのまま入っています（フォルダ `.cursor/agents/`）。

---

## 1. サブエージェントって何？

**たとえ話:** メインの AI が「班長」で、サブエージェントは「調査係」「チェック係」みたいな **別クラスの友だち** です。

| 役割 | 説明 |
|------|------|
| 班長（メインの Agent） | あなたと会話し、全体の作業を進める |
| サブエージェント | 班長から **1つのお題** をもらって、**別の部屋** で作業して、結果だけ返す |

**別の部屋** ＝ **別のコンテキスト（会話の記憶）** です。長いコード検索をサブに任せると、メインのチャットがすっきりします。

公式ドキュメントのイメージ（スクショは `assets/screenshots/01-official-docs-subagents-top.png`）:

![公式ドキュメントの冒頭](../assets/screenshots/01-official-docs-subagents-top.png)

---

## 2. ファイルはどこに置く？

| 種類 | 場所 | いつ使う？ |
|------|------|------------|
| **プロジェクト用**（おすすめ） | このリポジトリの `.cursor/agents/` | この教材・記事用の設定を GitHub で共有するとき |
| 自分の Mac 全体 | `~/.cursor/agents/` | どのプロジェクトでも同じ係を使いたいとき |

**note 講座ではまず `.cursor/agents/` だけ覚えれば OK** です。

### このプロジェクトのフォルダ構成

```text
cursor-subagents-note-course/
├── .cursor/
│   └── agents/          ← ここがサブエージェント置き場
│       ├── chugakusei-checker.md
│       ├── verifier.md
│       └── homework-debugger.md
├── docs/                ← 手順書・作業記録
├── assets/screenshots/  ← note 用スクショ
└── README.md
```

---

## 3. 1ファイルの書き方（コピペの型）

各サブエージェントは **Markdown ファイル（.md）** です。  
上の方に **YAML**（設定のラベル）、下に **AI への指示文** を書きます。

```markdown
---
name: 英小文字とハイフンだけ
description: いつこの係を呼ぶか（ここが最重要）
model: inherit
readonly: true
---

ここから下が、そのサブエージェントへの「仕事の説明」です。
```

### 主な設定項目（中学生向けに短く）

| 項目 | 意味 | 例 |
|------|------|-----|
| `name` | 呼び名（`/名前` で呼べる） | `verifier` |
| `description` | 班長が「誰に任せる？」と迷うときのヒント | 「テストが失敗したときに使う」 |
| `model` | どの AI 頭脳を使うか（通常は `inherit` で親と同じ） | `inherit` |
| `readonly` | `true` = ファイルを勝手に書き換えない係 | チェック専用なら `true` |
| `is_background` | `true` = バックグラウンドで動く（長い作業向け） | 必要なときだけ |

くわしくは [公式: Configuration fields](https://docs.grok.com/build/agents-window/subagents#configuration-fields) を参照してください。

---

## 4. まず1体だけ：プロトタイプ（中学生向け具体例）

**おすすめの最初の1体:** テスト前に「説明できる？」を確認する [`shiken-mae-check.md`](../.cursor/agents/shiken-mae-check.md)

設計の考え方とスクショ付き解説: [`docs/prototype/01-シンプル設計プロトタイプ.md`](../docs/prototype/01-シンプル設計プロトタイプ.md)

今すぐ試す一文:

```text
/shiken-mae-check 数学の一次方程式、例題を自分の言葉で説明できるか1問ずつ聞いて
```

## 5. このリポジトリのその他の係（慣れたら）

| ファイル | 名前 | 何をする係？ |
|----------|------|----------------|
| `chugakusei-checker.md` | 中学生チェック | 記事が難しすぎないか見る（読み取り専用） |
| `verifier.md` | 検証係 | 「本当に終わった？」を証拠付きで確認 |
| `homework-debugger.md` | デバッグ係 | エラーの原因を最小修正で直す |

実物は `.cursor/agents/` を Cursor で開いてください。

---

## 6. 使い方（チャットで言うだけ）

### 方法A: スラッシュで指名（おすすめ）

```text
/verifier .cursor/agents の3ファイルが揃っているか確認して
```

```text
/chugakusei-checker README の冒頭が中学生向けか見て
```

### 方法B: 普通の日本語で頼む

```text
homework-debugger サブエージェントで、このエラーを調べて
```

### 方法C: 並列（上級）

```text
記事の誤字チェックと、フォルダ構成の検証を並列でお願い
```

班長が複数のサブを同時に動かせます（公式: [Parallel execution](https://docs.grok.com/build/agents-window/subagents#parallel-execution)）。

---

## 7. サブエージェントと Skills の違い（超ざっくり）

| | サブエージェント | Skills |
|--|------------------|--------|
| イメージ | 別の部屋で働く係 | 班長が読む「マニュアル1枚」 |
| 向いていること | 長い調査・並列・独立したチェック | 決まった手順を毎回同じようにやる |
| 置き場所 | `.cursor/agents/*.md` | `.cursor/skills/.../SKILL.md` |

「changelog を書くだけ」なら Skill、「全部のテストを走らせて本当に直ったか疑う」ならサブエージェント、と覚えるとよいです。

---

## 8. note 講座用：スクショ checklist（`.cursor/rules` で強制）

Cursor の画面はバージョンで見た目が変わるので、**あなたの Mac で撮ったスクショ** を note に載せるのが一番わかりやすいです。  
撮影リストは [`assets/screenshots/README.md`](../assets/screenshots/README.md) にあります。

すでに入っているもの:

- `01-official-docs-subagents-top.png` … 公式ページ（2026-12-24 作業時）

---

講座作業時は `.cursor/rules/subagent-note-prototype-course.mdc` が **プロトタイプ優先・スクショ02〜06** を省略禁止にします。

## 9. 安全のルール（GitHub に載せちゃダメなもの）

- API キー、パスワード、`.env` の中身  
- `~/.cursor/mcp.json` にトークンを書いたもの  

これらは `.gitignore` で弾く設定にしてあります。うまくいかないときは班長に「git status で秘密ファイルが出ていないか見て」と頼んでください。

---

## 10. 次のステップ

1. このリポジトリを Cursor で **Open Folder** する  
2. `.cursor/agents/` のどれか1つを開いて、**description** を自分の言葉に少し変えてみる  
3. チャットで `/verifier` か `/chugakusei-checker` を試す  
4. note 用に `assets/screenshots/` に Cursor のスクショを足す  

作業の時系列メモ: [`docs/work-log/2026-12-24-initial-setup.md`](work-log/2026-12-24-initial-setup.md)

---

## 参考リンク

- [Agents Window subagents（公式）](https://docs.grok.com/build/agents-window/subagents)
- [Creating Custom Subagents（Cursor スキル要約）](https://github.com/koukipapa/cursor-subagents-note-course/blob/main/README.md) … この README もあわせて読む