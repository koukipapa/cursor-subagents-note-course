# Cursor サブエージェント設定ハンズオン（note 講座用）

中学生でも [note](https://note.com) の記事を見ながら **Cursor のサブエージェント** を設定できることを目指した、教材用リポジトリです。

## このリポジトリでできること

- `.cursor/agents/` に **カスタムサブエージェント3体** のサンプルが入っています
- 手順書（日本語）: [`docs/このプロジェクトをcursorでサブエージェントを設定する方法.md`](docs/このプロジェクトをcursorでサブエージェントを設定する方法.md)
- note 執筆用アウトライン: [`docs/note-article/OUTLINE.md`](docs/note-article/OUTLINE.md)
- 作業記録・スクショ置き場: `docs/work-log/` / `assets/screenshots/`

## 強制ルール（講座作業）

`.cursor/rules/subagent-note-prototype-course.mdc` が **alwaysApply** で有効です。  
プロトタイプ優先・中学生向け表現・設定ポイントのスクショ 02〜06 は省略禁止です。

## いちばんわかりやすいたとえ（推奨）

**文化祭で教室喫茶を出す** = オーケストレーションの見本です。

| 読む | 触る |
|------|------|
| [`docs/analogy/文化祭-喫茶店で学ぶオーケストレーション.md`](docs/analogy/文化祭-喫茶店で学ぶオーケストレーション.md) | 下の「プロトタイプを開く」を実行 |

- **実行委員長** → 班長（メイン Agent）
- **接客リハ係** → `shiken-mae-check`
- **計画案** → `lesson-planner`
- **宣伝** → `senden-writer`
- **開店前チェック** → `verifier`

（数学の例は [`prototype/math-check-app/`](prototype/math-check-app/) に残しています）

### プロトタイプを開く（ホーム `~` からでもOK）

```bash
/Users/apple/Projects/cursor-subagents-note-course/open-bunkasai-demo.sh
```

文化祭デモ。数学版は `open-math-demo.sh`。

※ `open prototype/...` だけだと **今いるフォルダ** 基準なので、`~` では開けません。フルパスか上記スクリプトを使ってください。

## 5分で試す（プロトタイプ）

1. [Cursor](https://cursor.com) でこのフォルダを開く  
2. 左のファイルツリーで `.cursor/agents/verifier.md` を開き、中身をざっと読む  
3. Agent チャットに次を貼る:

```text
/shiken-mae-check 数学の一次方程式、例題を自分の言葉で説明できるか1問ずつ聞いて
```

くわしい設計: [`docs/prototype/01-シンプル設計プロトタイプ.md`](docs/prototype/01-シンプル設計プロトタイプ.md)

## オーケストレーション（指揮は誰？）

**係は `.cursor/agents/` にいる。指揮するのはメイン Agent（班長）。**  
図解とコピペ用の依頼文:

- [`docs/architecture/オーケストレーションの全体像.md`](docs/architecture/オーケストレーションの全体像.md)
- [`docs/examples/講座パイプライン-班長への依頼.md`](docs/examples/講座パイプライン-班長への依頼.md)

## サブエージェント一覧

| name | 用途 |
|------|------|
| `lesson-planner` | 複数サブの実行順を設計（パイプラインの設計図） |
| `chugakusei-checker` | 説明文が中学生に伝わるかチェック（readonly） |
| `verifier` | 完了報告を証拠付きで検証 |
| `homework-debugger` | エラー・テスト失敗のデバッグ |
| `shiken-mae-check` | テスト前の理解チェック（プロトタイプ） |

## 公式ドキュメント

設定の根拠は Cursor / Grok Build 公式です:

- https://docs.grok.com/build/agents-window/subagents

## ライセンス・注意

- 教育・記事引用用のサンプルです。秘密情報はコミットしないでください（`.gitignore` 参照）。
- 記事本編は著者の note アカウントで公開予定です。この GitHub は **再現用のコードと設定** を配布します。

## 関連

note 記事制作の親リポジトリ（別プロジェクト）: [note-article-make-agent](https://github.com/koukipapa/note-article-make-agent)