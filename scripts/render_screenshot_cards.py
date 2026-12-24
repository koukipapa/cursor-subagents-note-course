#!/usr/bin/env python3
"""教材用スクショ（Cursor風カード）を PNG 生成する。note 講座向け。"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / "assets" / "screenshots"
W, H = 1200, 680
BG = (30, 30, 30)
PANEL = (37, 37, 38)
ACCENT = (78, 201, 176)
TEXT = (204, 204, 204)
MUTED = (120, 120, 120)
BLUE = (86, 156, 214)
STR = (206, 145, 120)


def font(size: int, bold: bool = False):
    paths = [
        "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc" if bold else "/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc",
        "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size=size)
        except OSError:
            continue
    return ImageFont.load_default()


def new_canvas(title: str):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((24, 20), title, fill=ACCENT, font=font(22, True))
    d.text((24, 52), "教材用イメージ（実際の Cursor と見た目は少し違います）", fill=MUTED, font=font(14))
    return im, d


def save(name: str, im: Image.Image):
    path = OUT / name
    im.save(path, "PNG")
    print("wrote", path)


def shot_02():
    im, d = new_canvas("ポイント02：サブエージェントの置き場所")
    d.rectangle([24, 90, 360, H - 40], fill=PANEL)
    d.text((40, 110), "EXPLORER", fill=MUTED, font=font(12, True))
    lines = [
        "▼ cursor-subagents-note-course",
        "  ▼ .cursor",
        "    ▼ agents",
        "      shiken-mae-check.md",
        "      verifier.md",
        "      homework-debugger.md",
    ]
    y = 140
    for line in lines:
        color = ACCENT if line.strip().endswith(".md") and "shiken" in line else TEXT
        if "shiken" in line:
            d.rectangle([36, y - 2, 348, y + 22], fill=(55, 55, 60))
        d.text((40, y), line, fill=color, font=font(15))
        y += 28
    d.text((400, 200), "ここに .md を置くと\nCursor が「係」として読み込みます", fill=TEXT, font=font(20))
    save("02-folder-agents.png", im)


def shot_03():
    im, d = new_canvas("ポイント03：name と description（いつ呼ぶか）")
    d.rectangle([24, 90, W - 24, H - 40], fill=PANEL)
    code = [
        (1, "---", BLUE),
        (2, "name: shiken-mae-check", TEXT),
        (3, "description: テスト前に例題を自分の言葉で", STR),
        (4, "  説明できるか確認する練習相手", STR),
        (5, "model: inherit", TEXT),
        (6, "readonly: true", ACCENT),
        (7, "---", BLUE),
    ]
    y = 120
    for ln, txt, col in code:
        d.text((48, y), f"{ln:2}", fill=MUTED, font=font(16))
        d.text((88, y), txt, fill=col, font=font(16))
        y += 32
    d.text((48, y + 20), "★ description が「班長の指名リスト」の説明文になります", fill=ACCENT, font=font(18, True))
    save("03-yaml-name-description.png", im)


def shot_04():
    im, d = new_canvas("ポイント04：本文は短い「仕事の指示」")
    d.rectangle([24, 90, W - 24, H - 40], fill=PANEL)
    body = [
        "あなたは優しい先輩です。テスト直前の理解チェックだけ。",
        "",
        "1. 質問は1つずつ",
        "2. 丸写しさせない → 自分の言葉で",
        "3. 出力：できていること / もう一歩 / 次の質問",
        "4. ファイルは変更しない",
    ]
    y = 120
    for line in body:
        d.text((48, y), line, fill=TEXT, font=font(18))
        y += 36
    save("04-body-instructions.png", im)


def shot_05():
    im, d = new_canvas("ポイント05：readonly: true ＝ 書き換えない係")
    d.rectangle([24, 90, W - 24, 220], fill=(50, 40, 40))
    d.text((48, 115), "readonly: true", fill=(255, 180, 120), font=font(28, True))
    d.text((48, 165), "チェック・質問だけ。プロジェクトのファイルは勝手に編集しない", fill=TEXT, font=font(20))
    d.text((48, 260), "テスト前の練習相手 → readonly 向き", fill=ACCENT, font=font(22))
    d.text((48, 310), "バグを直す係 → readonly は付けない（homework-debugger）", fill=TEXT, font=font(20))
    save("05-readonly-flag.png", im)


def shot_06():
    im, d = new_canvas("ポイント06：/名前 で呼ぶ")
    d.rectangle([780, 90, W - 24, H - 40], fill=PANEL)
    d.text((800, 110), "AGENT チャット", fill=MUTED, font=font(12, True))
    d.rectangle([800, 140, W - 44, 220], fill=(38, 79, 120))
    d.text((816, 155), "/shiken-mae-check", fill=ACCENT, font=font(18, True))
    d.text((816, 185), "数学の一次方程式、説明できるか1問ずつ", fill=TEXT, font=font(15))
    d.rectangle([800, 240, W - 44, 360], fill=(55, 55, 60))
    d.text((816, 255), "理解チェック係：", fill=ACCENT, font=font(16, True))
    d.text((816, 285), "「xを求めるとき、最初に何をする？」", fill=TEXT, font=font(16))
    d.text((48, 200), "スラッシュ + name で\nその係だけお題を渡せます", fill=TEXT, font=font(24))
    save("06-slash-invoke-example.png", im)


def shot_09():
    """画面プロトタイプ（math-check-app）の教材用キャプチャ。"""
    im = Image.new("RGB", (720, 900), (244, 247, 251))
    d = ImageDraw.Draw(im)
    d.text((200, 28), "📐 理解チェック練習", fill=(30, 41, 59), font=font(26, True))
    d.text((120, 68), "暗記じゃなく、自分の言葉で説明できるか確認", fill=(100, 116, 139), font=font(15))
    d.rounded_rectangle([200, 100, 520, 132], radius=20, fill=(219, 234, 254))
    d.text((215, 108), "本番AI → Cursor shiken-mae-check", fill=(37, 99, 235), font=font(13, True))
    d.rounded_rectangle([40, 150, 680, 820], radius=24, fill=(255, 255, 255))
    d.text((60, 175), "数学 · 一次方程式 · 質問は1つずつ", fill=(100, 116, 139), font=font(14))
    d.rounded_rectangle([60, 200, 620, 290], radius=16, fill=(241, 245, 249))
    d.text((76, 215), "理解チェック係", fill=(100, 116, 139), font=font(12, True))
    d.text(
        (76, 235),
        "例題 x + 3 = 7 を解くとき、\n最初に何をするか説明してみて。",
        fill=(30, 41, 59),
        font=font(17),
        spacing=6,
    )
    d.rounded_rectangle([220, 310, 620, 380], radius=16, fill=(37, 99, 235))
    d.text((240, 330), "あなた", fill=(219, 234, 254), font=font(12, True))
    d.text((240, 348), "両辺から3を引いて x だけにする", fill=(255, 255, 255), font=font(16))
    d.rounded_rectangle([60, 400, 620, 520], radius=16, fill=(241, 245, 249))
    d.text((76, 415), "理解チェック係", fill=(100, 116, 139), font=font(12, True))
    d.text((76, 438), "できていること: 両辺に同じ操作が言えている", fill=(5, 150, 105), font=font(15))
    d.text((76, 468), "もう一歩: なぜ両辺から同じ数かを足そう", fill=(217, 119, 6), font=font(15))
    d.rounded_rectangle([60, 540, 620, 650], radius=16, fill=(254, 243, 199))
    d.text((76, 558), "班長まとめ（オーケストレーション）", fill=(180, 83, 9), font=font(13, True))
    d.text((76, 582), "今日のできたこと3つ / 明日やること1つ", fill=(30, 41, 59), font=font(16))
    d.rounded_rectangle([60, 700, 620, 760], radius=12, fill=(37, 99, 235))
    d.text((280, 722), "送信", fill=(255, 255, 255), font=font(18, True))
    d.text((48, 840), "prototype/math-check-app/index.html をブラウザで開く", fill=(100, 116, 139), font=font(13))
    save("09-math-check-app-prototype.png", im)


def shot_08():
    im, d = new_canvas("ポイント08：オーケストレーション（班長が係を順番に起動）")
    boxes = [
        (80, 120, 200, 200, "あなた", TEXT),
        (280, 120, 460, 200, "班長\nメインAgent", ACCENT),
        (560, 100, 720, 180, "chugakusei\n-checker", BLUE),
        (560, 220, 720, 300, "verifier", BLUE),
        (780, 120, 1100, 280, "班長が結果を\n1本にまとめて返す", STR),
    ]
    for x1, y1, x2, y2, label, col in boxes:
        d.rounded_rectangle([x1, y1, x2, y2], radius=12, fill=PANEL, outline=col, width=2)
        d.multiline_text((x1 + 16, y1 + 20), label, fill=col, font=font(17), spacing=6)
    d.line([(200, 160), (280, 160)], fill=MUTED, width=2)
    d.polygon([(275, 155), (285, 160), (275, 165)], fill=MUTED)
    d.line([(460, 140), (560, 140)], fill=MUTED, width=2)
    d.polygon([(555, 135), (565, 140), (555, 145)], fill=MUTED)
    d.line([(460, 260), (540, 260), (540, 260), (560, 260)], fill=MUTED, width=2)
    d.line([(720, 190), (780, 190)], fill=MUTED, width=2)
    d.text((48, 360), "※ オーケストレーター＝班長。係の .md は「レシピ」だけ", fill=ACCENT, font=font(20, True))
    d.text((48, 400), "Task → サブ → 結果が班長に戻る → 次のサブ、を班長が繰り返す", fill=TEXT, font=font(18))
    save("08-orchestration-flow.png", im)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    shot_02()
    shot_03()
    shot_04()
    shot_05()
    shot_06()
    shot_08()
    shot_09()


if __name__ == "__main__":
    main()