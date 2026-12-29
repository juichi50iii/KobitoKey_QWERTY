"""KobitoKey_QWERTY 用のキーマップ SVG 生成スクリプト。

`config/KobitoKey.keymap` の定義に対応する各レイヤー（Layer 0〜6）の SVG 図を
`docs/keymap_layer0.svg` 〜 `docs/keymap_layer6.svg` として生成します。

使い方（リポジトリルートまたは任意のディレクトリから実行可能）:
    python3 scripts/generate_keymap_svgs.py
"""

import os
from xml.sax.saxutils import escape

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR = os.path.join(REPO_ROOT, "docs")

CAP_PATH = (
    "M18.75,-45.00L28.23,-44.89L32.10,-44.55L34.99,-43.98L37.31,-43.18"
    "L39.23,-42.13L40.82,-40.82L42.13,-39.23L43.18,-37.31L43.98,-34.99"
    "L44.55,-32.10L44.89,-28.23L45.00,-18.75L45.00,18.75L44.89,28.23"
    "L44.55,32.10L43.98,34.99L43.18,37.31L42.13,39.23L40.82,40.82"
    "L39.23,42.13L37.31,43.18L34.99,43.98L32.10,44.55L28.23,44.89"
    "L18.75,45.00L-18.75,45.00L-28.23,44.89L-32.10,44.55L-34.99,43.98"
    "L-37.31,43.18L-39.23,42.13L-40.82,40.82L-42.13,39.23L-43.18,37.31"
    "L-43.98,34.99L-44.55,32.10L-44.89,28.23L-45.00,18.75L-45.00,-18.75"
    "L-44.89,-28.23L-44.55,-32.10L-43.98,-34.99L-43.18,-37.31L-42.13,-39.23"
    "L-40.82,-40.82L-39.23,-42.13L-37.31,-43.18L-34.99,-43.98L-32.10,-44.55"
    "L-28.23,-44.89L-18.75,-45.00Z"
)

# 物理キー座標（左手・右手それぞれのローカル座標）
# 左手グループ: translate(-22.2, 348.6)
# 右手グループ: translate( 22.2, 348.6)
LEFT_COORDS = {
    0: (-590.2, -510.8), 1: (-494.2, -540.0), 2: (-398.2, -552.0), 3: (-302.2, -540.0), 4: (-206.2, -528.0),
    10: (-590.2, -414.8), 11: (-494.2, -444.0), 12: (-398.2, -456.0), 13: (-302.2, -444.0), 14: (-206.2, -432.0),
    20: (-590.2, -318.8), 21: (-494.2, -348.0), 22: (-398.2, -360.0), 23: (-302.2, -348.0), 24: (-206.2, -336.0),
    30: (-590.2, -222.8), 31: (-494.2, -252.0), 32: (-264.0, -222.8), 33: (-168.0, -222.8), 34: (-72.0, -222.8),
}

RIGHT_COORDS = {
    5: (206.2, -528.0), 6: (302.2, -540.0), 7: (398.2, -552.0), 8: (494.2, -540.0), 9: (590.2, -510.8),
    15: (206.2, -432.0), 16: (302.2, -444.0), 17: (398.2, -456.0), 18: (494.2, -444.0), 19: (590.2, -414.8),
    25: (206.2, -336.0), 26: (302.2, -348.0), 27: (398.2, -360.0), 28: (494.2, -348.0), 29: (590.2, -318.8),
    35: (72.0, -222.8), 36: (168.0, -222.8), 37: (264.0, -222.8), 38: (494.2, -252.0), 39: (590.2, -222.8),
}

CSS = """
.bg { fill: #f8fafc; stroke: #e2e8f0; stroke-width: 2; }
.ball .bface { fill: #e2e8f0; stroke: #cbd5e1; stroke-width: 2; }
.ball.active .bface { fill: #dbeafe; stroke: #60a5fa; stroke-width: 2.5; }
.ball .ico { fill: none; stroke: #475569; stroke-linecap: round; stroke-linejoin: round; }
.ball .ico-fill { fill: #475569; stroke: none; }
.key .cap { fill: #ffffff; stroke: #cbd5e1; stroke-width: 2; }
.key.trans .cap { fill: #f1f5f9; stroke: #e2e8f0; stroke-width: 1.5; }
.key.held .cap { fill: #eef2ff; stroke: #6366f1; stroke-width: 2.5; }
.key.accent .cap { fill: #ecfeff; stroke: #06b6d4; stroke-width: 2; }
.holdband.layer { fill: #e0e7ff; }
.holdband.mod { fill: #fef3c7; }
.t { fill: #0f172a; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-weight: 600; text-anchor: middle; }
.key.trans .t { fill: #94a3b8; font-weight: 400; }
.key.held .t { fill: #4338ca; }
.hold { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-weight: 700; font-size: 15px; text-anchor: middle; }
.hold.layer { fill: #3730a3; }
.hold.mod { fill: #92400e; }
.cmb rect { fill: #f1f5f9; stroke: #94a3b8; stroke-width: 1.5; }
.cmb text { fill: #334155; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 13px; font-weight: 600; text-anchor: middle; }
.cmb-line { fill: none; stroke: #64748b; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.cmb-dot { fill: #64748b; }
.layer-badge rect { fill: #f1f5f9; stroke: #94a3b8; stroke-width: 2; }
.layer-badge text { fill: #1e293b; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 20px; font-weight: 700; text-anchor: middle; }
"""


def k(tap, hold=None, hold_kind="layer", kind="normal", size=None):
    """キー定義オブジェクトを生成する。"""
    return {"tap": tap, "hold": hold, "hold_kind": hold_kind, "kind": kind, "size": size}


TRANS = k("▽", kind="trans", size=18)


def held(label="HELD"):
    """現在のレイヤーを起動しているホールド中キーを生成する。"""
    return k(label, kind="held", size=16)


def font_size_for(text, explicit):
    """ラベル文字数に応じたフォントサイズを返す。"""
    if explicit:
        return explicit
    n = len(text)
    if n <= 2:
        return 25
    if n <= 4:
        return 19
    if n <= 6:
        return 15
    return 13


def render_key(x, y, cell):
    """1キー分の SVG <g> 要素を生成する。"""
    cls = ["key"]
    if cell["kind"] in ("trans", "held", "accent"):
        cls.append(cell["kind"])

    parts = [f'<g class="{" ".join(cls)}" transform="translate({x},{y})">']
    parts.append(f'<path class="cap" d="{CAP_PATH}"/>')

    tap = cell["tap"]
    hold = cell["hold"]
    fs = font_size_for(tap, cell["size"])

    if hold:
        hk = cell["hold_kind"]
        parts.append(f'<rect class="holdband {hk}" x="-45" y="15" width="90" height="30" clip-path="url(#capclip)"/>')
        parts.append(f'<text class="hold {hk}" x="0" y="30" dy="0.36em">{escape(hold)}</text>')
        parts.append(f'<text class="t" x="0" y="-14" dy="0.36em" font-size="{fs}">{escape(tap)}</text>')
    else:
        parts.append(f'<text class="t" x="0" y="0" dy="0.36em" font-size="{fs}">{escape(tap)}</text>')

    parts.append("</g>")
    return "".join(parts)


def render_combo(cx, cy, label, w=46, targets=None):
    """コンボ（同時押し）バッジと、必要に応じた対象キーへの接続線 SVG 要素を生成する。"""
    hw = w / 2
    parts = []
    if targets:
        for tx, ty in targets:
            sx = cx - hw if tx < cx else cx + hw
            parts.append(f'<path class="cmb-line" d="M{sx},{cy} L{tx},{cy} L{tx},{ty}"/>')
            parts.append(f'<circle class="cmb-dot" cx="{tx}" cy="{ty}" r="3.5"/>')
    parts.append(
        f'<g class="cmb" transform="translate({cx},{cy})">'
        f'<rect x="{-hw}" y="-13" width="{w}" height="26" rx="10"/>'
        f'<text x="0" y="0" dy="0.36em">{escape(label)}</text>'
        f'</g>'
    )
    return "".join(parts)


def render_svg(filename, layer_title, keys, combos=None, left_ball_active=False, right_ball_active=False, right_ball_mode="cursor"):
    """1レイヤー分の SVG ファイルを書き出す。"""
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-702.4 -293.4 1404.8 509.2">',
        f"<style>{CSS}</style>",
        '<defs><clipPath id="capclip"><path d="' + CAP_PATH + '"/></clipPath></defs>',
        '<rect class="bg" x="-700" y="-291" width="1400" height="504.4" rx="18"/>',
        '<g class="layer-badge" transform="translate(0,-215)">'
        '<rect x="-125" y="-22" width="250" height="44" rx="12"/>'
        f'<text x="0" y="0" dy="0.36em">{escape(layer_title)}</text>'
        '</g>',
    ]

    # 左トラックボール: 全レイヤーで上下スクロールのみ（KobitoKey_left.overlay で X軸 0倍）
    lb_cls = "ball active" if left_ball_active else "ball"
    lines.append('<g transform="translate(-22.2,348.6)">')
    lines.append(
        f'<g class="{lb_cls}" transform="translate(-80.4,-348.6)">'
        '<circle class="bface" r="57.6"/>'
        '<g class="ico" transform="scale(1.4)" stroke-width="1.6">'
        '<path d="M0,-14 L0,14 M-4.5,-9.5 L0,-14 L4.5,-9.5 M-4.5,9.5 L0,14 L4.5,9.5"/>'
        '</g></g>'
    )
    for idx, (x, y) in LEFT_COORDS.items():
        lines.append(render_key(x, y, keys[idx]))
    lines.append("</g>")

    # 右トラックボール: 通常はカーソル移動、Layer 4 のみ上下左右スクロール
    rb_cls = "ball active" if right_ball_active else "ball"
    if right_ball_mode == "scroll":
        right_ico = (
            '<g class="ico" transform="scale(1.4)" stroke-width="1.6">'
            '<path d="M0,-14 L0,14 M-14,0 L14,0 M-4.5,-9.5 L0,-14 L4.5,-9.5 M-4.5,9.5 L0,14 L4.5,9.5 M-9.5,-4.5 L-14,0 L-9.5,4.5 M9.5,-4.5 L14,0 L9.5,4.5"/>'
            '</g>'
        )
    else:
        right_ico = (
            '<g class="ico-fill" transform="scale(1.4)">'
            '<path d="M-6,-13 L-6,10 L-0.5,5 L3.5,13.5 L7,12 L3,3.5 L10,3.5 Z"/>'
            '</g>'
        )
    lines.append('<g transform="translate(22.2,348.6)">')
    lines.append(
        f'<g class="{rb_cls}" transform="translate(80.4,-348.6)">'
        '<circle class="bface" r="57.6"/>'
        f'{right_ico}</g>'
    )
    for idx, (x, y) in RIGHT_COORDS.items():
        lines.append(render_key(x, y, keys[idx]))
    lines.append("</g>")

    if combos:
        for item in combos:
            cx, cy, label, w = item[:4]
            targets = item[4] if len(item) > 4 else None
            lines.append(render_combo(cx, cy, label, w, targets))

    lines.append("</svg>")
    os.makedirs(DOCS_DIR, exist_ok=True)
    with open(os.path.join(DOCS_DIR, filename), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    # Layer 0: DEFAULT (QWERTY)
    l0 = {
        0: k("Q"), 1: k("W"), 2: k("E"), 3: k("R"), 4: k("T"),
        5: k("Y"), 6: k("U"), 7: k("I", "L4"), 8: k("O"), 9: k("P"),
        10: k("A"), 11: k("S"), 12: k("D"), 13: k("F"), 14: k("G"),
        15: k("H"), 16: k("J"), 17: k("K", "L6"), 18: k("L"), 19: k(";"),
        20: k("Z"), 21: k("X"), 22: k("C"), 23: k("V"), 24: k("B"),
        25: k("N"), 26: k("M"), 27: k(","), 28: k("."), 29: k("'"),
        30: k("⇧"), 31: k("⌥"), 32: k("⌘"), 33: k("Space", "L2", size=17), 34: k("⌃"),
        35: k("⌫"), 36: k("⏎", "L1"), 37: k("⇧"), 38: k("⇧"), 39: k("/", "⌥", hold_kind="mod"),
    }
    l0_combos = [
        (-564.4, -176.8, "Esc", 42),
        (-564.4, -80.8, "⇥", 34),
        (-372.4, -101.4, "英数", 44),
        (372.4, -101.4, "かな", 44),
        (420.4, -267.0, "⌃↓", 44, [(324.4, -236.4), (516.4, -236.4)]),
        (142.2, 125.8, "⌃", 34),
        (238.2, 125.8, "⌘", 34),
    ]
    render_svg("keymap_layer0.svg", "Layer 0: DEFAULT", l0, combos=l0_combos)

    # Layer 1: NUMBER
    l1 = {i: TRANS for i in range(40)}
    l1.update({
        1: k("7"), 2: k("8"), 3: k("9"),
        5: k("-"), 6: k("`"), 7: k("↑"), 8: k("#"),
        10: k("="), 11: k("4"), 12: k("5"), 13: k("6"),
        15: k("+"), 16: k("←"), 17: k("↓"), 18: k("→"),
        21: k("1"), 22: k("2"), 23: k("3"),
        25: k("*"), 26: k("/"), 27: k("["), 28: k("]"), 29: k("\\"),
        31: k("0"), 33: k("⇧"),
        36: held("(⏎)"), 38: k("("), 39: k(")"),
    })
    render_svg("keymap_layer1.svg", "Layer 1: NUMBER", l1)

    # Layer 2: FUNCTION
    l2 = {i: TRANS for i in range(40)}
    l2.update({
        0: k("BT 1", size=17), 1: k("BT 2", size=17), 2: k("BT 3", size=17), 3: k("BT 4", size=17), 4: k("BT 5", size=17),
        5: k("F1"), 6: k("F2"), 7: k("F3"), 8: k("F4"), 9: k("F5"),
        14: k("BT CLR", size=15),
        15: k("F6"), 16: k("F7"), 17: k("F8"), 18: k("F9"), 19: k("F10"),
        24: k("BT ALL", size=15),
        25: k("F11"), 26: k("F12"),
        33: held("(Space)"), 35: k("DEL", size=18),
    })
    render_svg("keymap_layer2.svg", "Layer 2: FUNCTION", l2)

    # Layer 3: MOUSE
    l3 = {i: TRANS for i in range(40)}
    l3.update({
        5: k("進む", "⌘→", hold_kind="mod", size=16),
        6: k("MB1", kind="accent", size=18),
        7: k("MB3", "L4", kind="accent", size=18),
        8: k("MB2", kind="accent", size=18),
        9: k("P", "L5"),
        15: k("戻る", "⌘←", hold_kind="mod", size=16),
        17: k("(K)", "L6", kind="trans"),
        30: k("⇧"), 32: k("⌘"), 33: k("⌥"), 34: k("to 0", kind="accent", size=18),
    })
    l3_combos = [(420.4, -267.0, "⌃↓", 44, [(324.4, -236.4), (516.4, -236.4)])]
    render_svg("keymap_layer3.svg", "Layer 3: MOUSE", l3, combos=l3_combos, right_ball_active=True)

    # Layer 4: SCROLL
    l4 = {i: TRANS for i in range(40)}
    l4.update({
        5: k("タブ復活", "⌘⇧T", hold_kind="mod", size=14),
        6: k("前タブ", "⌃⇧⇥", hold_kind="mod", size=15),
        7: held("(I)"),
        8: k("次タブ", "⌃⇥", hold_kind="mod", size=15),
        15: k("新規タブ", "⌘T", hold_kind="mod", size=14),
        16: k("S"), 17: k("G"), 18: k("D"), 19: k("R"),
        25: k("閉じる", "⌘W", hold_kind="mod", size=15),
        26: k("音量↓", "MUTE", hold_kind="mod", size=15),
        27: k("音量↑", size=16),
        35: k("MsnCtrl", "⌃↑", hold_kind="mod", size=13),
        36: k("Desk左", "⌃←", hold_kind="mod", size=15),
        37: k("Desk右", "⌃→", hold_kind="mod", size=15),
    })
    render_svg("keymap_layer4.svg", "Layer 4: SCROLL", l4, right_ball_active=True, right_ball_mode="scroll")

    # Layer 5: DPI / SNIPE
    l5 = {i: TRANS for i in range(40)}
    l5[9] = held("(P)")
    render_svg("keymap_layer5.svg", "Layer 5: DPI / SNIPE", l5, right_ball_active=True)

    # Layer 6: WINDOW
    l6 = {i: TRANS for i in range(40)}
    l6.update({
        15: k("左上", "⌘⌃←", hold_kind="mod", size=16),
        16: k("右上", "⌘⌃→", hold_kind="mod", size=16),
        17: held("(K)"),
        18: k("App切替", "⌘⇥", hold_kind="mod", size=14),
        25: k("左下", "⌘⌃⇧←", hold_kind="mod", size=16),
        26: k("右下", "⌘⌃⇧→", hold_kind="mod", size=16),
        35: k("最大化", "⌘⌥F", hold_kind="mod", size=15),
        36: k("左寄せ", "⌘⌥←", hold_kind="mod", size=15),
        37: k("右寄せ", "⇧", hold_kind="mod", size=16),
    })
    render_svg("keymap_layer6.svg", "Layer 6: WINDOW", l6)
    print(f"Generated 7 SVG files in {DOCS_DIR}")


if __name__ == "__main__":
    main()
