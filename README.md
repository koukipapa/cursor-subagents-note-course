# Cursor サブエージェント設定ハンズオン（note 講座用）

中学生でも [note](https://note.com) の記事を見ながら **Cursor のサブエージェント** を設定できることを目指した、教材用リポジトリです。

## このリポジトリでできること

- `.cursor/agents/` に **カスタムサブエージェント3体** のサンプルが入っています
- 手順書（日本語）: [`docs/このプロジェクトをcursorでサブエージェントを設定する方法.md`](docs/このプロジェクトをcursorでサブエージェントを設定する方法.md)
- note 執筆用アウトライン: [`docs/note-article/OUTLINE.md`](docs/note-article/OUTLINE.md)
- 作業記録・スクショ置き場: `docs/work-log/` / `assets/screenshots/`

## 5分で試す

1. [Cursor](https://cursor.com) でこのフォルダを開く  
2. 左のファイルツリーで `.cursor/agents/verifier.md` を開き、中身をざっと読む  
3. Agent チャットに次を貼る:

```text
/verifier このリポジトリに .cursor/agents が3つあるか確認して
```

## サブエージェント一覧

| name | 用途 |
|------|------|
| `chugakusei-checker` | 説明文が中学生に伝わるかチェック（readonly） |
| `verifier` | 完了報告を証拠付きで検証 |
| `homework-debugger` | エラー・テスト失敗のデバッグ |

## 公式ドキュメント

設定の根拠は Cursor / Grok Build 公式です:

- https://docs.grok.com/build/agents-window/subagents

## ライセンス・注意

- 教育・記事引用用のサンプルです。秘密情報はコミットしないでください（`.gitignore` 参照）。
- 記事本編は著者の note アカウントで公開予定です。この GitHub は **再現用のコードと設定** を配布します。

## 関連

note 記事制作の親リポジトリ（別プロジェクト）: [note-article-make-agent](https://github.com/koukipapa/note-article-make-agent)