#!/usr/bin/env bash
# どのディレクトリから実行しても文化祭プロトタイプを開く
ROOT="$(cd "$(dirname "$0")" && pwd)"
open "$ROOT/prototype/bunkasai-cafe-app/index.html"