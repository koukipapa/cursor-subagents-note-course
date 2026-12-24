# 作業記録 2026-12-24 — リポジトリ初期セットアップ

note 講座「Cursor でサブエージェントを設定する」用の教材リポジトリを用意した記録です。

## 目的

- 公式 [Agents Window subagents](https://docs.grok.com/build/agents-window/subagents) を読み解き、中学生向けの手順書に落とす
- `.cursor/agents/` に再現可能なサンプルを置く
- GitHub 公開用に `.gitignore` で秘密情報を除外する

## 実施したこと

| 時刻（目安） | 作業 | 結果 |
|--------------|------|------|
| 午後 | 公式ドキュメントを読む | 配置場所・YAML 形式・`/name` 呼び出しを整理 |
| 午後 | `.cursor/agents/` に3ファイル作成 | `chugakusei-checker`, `verifier`, `homework-debugger` |
| 午後 | 手順書 `docs/このプロジェクトをcursorでサブエージェントを設定する方法.md` | 完了 |
| 午後 | 公式ページのスクショ取得 | `assets/screenshots/01-official-docs-subagents-top.png` |

## note 用にあとで撮るスクショ（Cursor 側）

1. フォルダを開いたときの `.cursor/agents/` が見えるエクスプローラー  
2. `verifier.md` を開いたエディタ（YAML の `---` 部分が見える）  
3. チャットで `/verifier` を送った直後の画面  
4. サブエージェントのタスクカード／完了メッセージが返ってきた画面  

詳細 checklist: [`assets/screenshots/README.md`](../../assets/screenshots/README.md)

## 参照した公式の要点（メモ）

- プロジェクト用: `.cursor/agents/*.md`
- ビルトイン: Explore / Browser（自分で作らなくてよい）
- `description` が「いつ任せるか」の判断材料になる
- Skills は単発手順、サブエージェントは長め・並列・別コンテキスト向き

## 次のアクション

- [ ] GitHub リポジトリ作成・push
- [ ] note 下書き（`docs/note-article/OUTLINE.md` ベース）
- [ ] Cursor 画面スクショ 4 枚を `assets/screenshots/` に追加