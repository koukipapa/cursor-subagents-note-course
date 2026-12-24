# 作業記録 2026-12-24（午後）— プロトタイプ・Rule・スクショ

## 依頼内容

- 中学生向けの**具体例**でシンプルなエージェント設計をプロトタイプ表示
- 設定のポイントを**スクショ**
- 作業依頼を **rules にして強制力**

## 実施

| 項目 | 成果物 |
|------|--------|
| 具体例（1仕事だけ） | `.cursor/agents/shiken-mae-check.md` |
| 設計解説 | `docs/prototype/01-シンプル設計プロトタイプ.md` |
| 強制 Rule | `.cursor/rules/subagent-note-prototype-course.mdc`（`alwaysApply: true`） |
| スクショ 02〜06 | `assets/screenshots/02-*.png` … `06-*.png`（教材用カード、`scripts/render_screenshot_cards.py`） |
| スクショ 07 | `07-official-configuration-fields.png`（公式 docs の Configuration fields） |

## Rule が強制すること（要約）

1. 説明は **プロトタイプ（shiken-mae-check）から** 始める  
2. 中学生向けのたとえ・短い文・コピペ1行プロンプト  
3. 設定ポイント説明時は **02〜06 スクショ** を揃える（未撮影は work-log に記録）  
4. 完成報告の定義をチェックリスト化

## 未対応（任意・品質向上）

- [ ] 実機 Cursor のエクスプローラー・チャット画面で 02〜06 を上書き
- [ ] `/shiken-mae-check` 実行結果のタスクカードスクショ（`05-cursor-subagent-result.png` 想定）

## 再生成コマンド

```bash
python3 scripts/render_screenshot_cards.py
```