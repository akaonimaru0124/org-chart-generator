#!/usr/bin/env python3
"""Generate an org-chart image of a one-person operation run with AI partners.

Public sample version (2026-12-05): the department labels are generic
examples — edit DEPTS to draw your own operation. No personal data,
account IDs, or application statuses are in this file.
Requires Pillow and a CJK font (paths below are for the author's machine;
adjust BOLD / REG to a font on yours).
"""
import os

from PIL import Image, ImageDraw, ImageFont

BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


def font(path, size):
    return ImageFont.truetype(path, size, index=0)


W = 2640
BG = (13, 18, 30)
PANEL = (22, 29, 45)
LINE = (90, 110, 150)
WHITE = (240, 244, 250)
SUB = (170, 182, 200)

DEPTS = [
    ("本業・副業", (64, 140, 255), [
        "本業 オフィスワーク",
        "副業タスクの一元管理",
        "週次レビュー",
    ]),
    ("アフィリエイト", (46, 190, 120), [
        "海外 SaaS Stack Picks",
        "国内 AIパートナーノート",
        "不動産 実家じまいガイド",
    ]),
    ("コンテンツ販売", (245, 160, 60), [
        "Tips / Brain",
        "note 記事群",
        "Gumroad ガイド",
    ]),
    ("動画・SNS", (200, 110, 240), [
        "TikTok @aipartner_norun",
        "Threads @aipartner_norun",
        "X 情報収集・検証",
    ]),
    ("受託・実験", (50, 190, 210), [
        "CrowdWorks 提案",
        "AI評価案件",
        "軽量バウンティ",
    ]),
    ("生活・その他", (235, 200, 70), [
        "懸賞管理",
        "LINEスタンプ",
        "街フォトコンテスト",
    ]),
]

img = Image.new("RGB", (W, 1460), BG)
d = ImageDraw.Draw(img)


def box(x, y, w, h, fill, outline=None, radius=18, width=2):
    d.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=fill,
                        outline=outline, width=width)


def text_center(cx, y, s, fnt, color=WHITE):
    tw = d.textlength(s, font=fnt)
    d.text((cx - tw / 2, y), s, font=fnt, fill=color)


def fit_font(s, path, start, max_w):
    size = start
    while size > 18:
        f = font(path, size)
        if d.textlength(s, font=f) <= max_w:
            return f
        size -= 2
    return font(path, 18)


# Title
text_center(W / 2, 36, "鬼殺三太夫 × ノルン　事業組織図", font(BOLD, 66))
text_center(W / 2, 122, "公開サンプル — 自分の運用体制を図にしたもの", font(REG, 32), SUB)

# Owner box
box(W / 2 - 330, 180, 660, 118, (30, 40, 64), outline=(255, 200, 90), width=3)
text_center(W / 2, 196, "鬼殺三太夫", font(BOLD, 48))
text_center(W / 2, 250, "オーナー / 最終意思決定", font(REG, 28), SUB)

# connector owner -> norun
d.line([W / 2, 298, W / 2, 330], fill=LINE, width=4)

# Norun box
box(W / 2 - 520, 330, 1040, 118, (30, 40, 64), outline=(90, 170, 255), width=3)
text_center(W / 2, 346, "ノルン（AIパートナー）", font(BOLD, 48))
text_center(W / 2, 400, "統括・運用 / 調査・制作・管理の実行", font(REG, 28), SUB)

# Bell box (Pickle, phone duty) — linked to Norun by mail / Drive
BELL_X, BELL_W = 1960, 600
d.line([W / 2 + 520, 389, BELL_X, 389], fill=LINE, width=4)
box(BELL_X, 330, BELL_W, 118, (30, 40, 64), outline=(120, 220, 160), width=3)
text_center(BELL_X + BELL_W / 2, 346, "ベル（Pickle）", font(BOLD, 44))
text_center(BELL_X + BELL_W / 2, 402, "電話担当 / 懸賞のWeb応募", font(REG, 27), SUB)
text_center((W / 2 + 520 + BELL_X) / 2, 344, "連携", font(REG, 24), SUB)

# bus
BUS_Y = 498
DEPT_Y = 548
COL_W = 408
GAP = 24
TOTAL = COL_W * 6 + GAP * 5
X0 = (W - TOTAL) // 2
centers = [X0 + i * (COL_W + GAP) + COL_W // 2 for i in range(6)]

d.line([W / 2, 448, W / 2, BUS_Y], fill=LINE, width=4)
d.line([centers[0], BUS_Y, centers[-1], BUS_Y], fill=LINE, width=4)
for cx in centers:
    d.line([cx, BUS_Y, cx, DEPT_Y], fill=LINE, width=4)

LEAF_H = 76
LEAF_GAP = 16
for i, (name, color, leaves) in enumerate(DEPTS):
    x = X0 + i * (COL_W + GAP)
    # department header
    box(x, DEPT_Y, COL_W, 92, color)
    f = fit_font(name, BOLD, 44, COL_W - 24)
    tw = d.textlength(name, font=f)
    d.text((x + (COL_W - tw) / 2, DEPT_Y + 20), name, font=f, fill=(10, 14, 22))
    # leaves
    ly = DEPT_Y + 92 + 22
    for leaf in leaves:
        box(x, ly, COL_W, LEAF_H, PANEL, outline=color, width=2)
        f = fit_font(leaf, REG, 33, COL_W - 28)
        tw = d.textlength(leaf, font=f)
        d.text((x + (COL_W - tw) / 2, ly + (LEAF_H - f.size) / 2 - 4), leaf,
               font=f, fill=WHITE)
        ly += LEAF_H + LEAF_GAP

# bottom strip: operations base
BASE_Y = 1080
box(X0, BASE_Y, TOTAL, 330, (18, 24, 38), outline=LINE, width=2)
text_center(W / 2, BASE_Y + 26, "運用基盤（ノルンが自動で回しているもの）", font(BOLD, 40), (140, 190, 255))
base_items = [
    "毎朝のメール要約／月曜の求人まとめ",
    "週次チェック（海外・国内アフィリエイト、メモリ容量）",
    "進捗・懸賞・運用・AI共同開発の各ダッシュボード",
    "AI共同開発: ChatGPT=構築、Claude=検証、Grok=X調査",
    "懸賞の新規巡回、軽量案件の巡回、サーバーの死活監視",
]
by = BASE_Y + 92
for item in base_items:
    text_center(W / 2, by, "・ " + item, font(REG, 33), SUB)
    by += 44

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "org-chart-sample.png")
img.save(out)
print("saved", out, img.size)
