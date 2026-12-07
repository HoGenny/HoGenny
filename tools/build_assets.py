#!/usr/bin/env python3
"""Build the SVG assets (light + dark) for the HoGenny profile README.

Text is shaped with HarfBuzz and converted to vector paths, so the images look
the same everywhere without loading fonts (GitHub serves SVGs with a CSP that
blocks font loading anyway).

usage: python3 tools/build_assets.py assets
needs: pip install fonttools uharfbuzz
       fonts in tools/fonts (not committed, SIL OFL):
         npm i pretendard geist
         cp node_modules/pretendard/dist/public/static/Pretendard-{Regular,Medium,SemiBold,Bold}.otf tools/fonts/
         cp node_modules/geist/dist/fonts/geist-sans/Geist-Bold.ttf tools/fonts/
         cp node_modules/geist/dist/fonts/geist-mono/GeistMono-Medium.ttf tools/fonts/
       icons: Lucide (ISC) and simple-icons (CC0) paths bundled in tools/icons.json
"""
import json
import os
import sys

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
ICONS = json.load(open(os.path.join(HERE, "icons.json"), encoding="utf-8"))


# ---------------------------------------------------------------- fonts ----
def _ntos(v):
    return f"{v:.0f}" if abs(v - round(v)) < 1e-6 else f"{v:.1f}"


class Font:
    def __init__(self, path):
        self.tt = TTFont(path)
        self.order = self.tt.getGlyphOrder()
        self.gs = self.tt.getGlyphSet()
        self.upm = self.tt["head"].unitsPerEm
        self.hb = hb.Font(hb.Face(hb.Blob.from_file_path(path)))
        self.cache = {}

    def shape(self, text):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf, {"kern": True, "liga": True})
        out = []
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            if info.codepoint == 0:
                raise KeyError(f"missing glyph in {text!r}")
            out.append((info.codepoint, pos.x_advance, pos.x_offset, pos.y_offset))
        return out

    def path(self, gid):
        if gid not in self.cache:
            pen = SVGPathPen(self.gs, ntos=_ntos)
            self.gs[self.order[gid]].draw(pen)
            self.cache[gid] = pen.getCommands()
        return self.cache[gid]


FD = os.path.join(HERE, "fonts")
FONTS = {
    "reg": Font(os.path.join(FD, "Pretendard-Regular.otf")),
    "med": Font(os.path.join(FD, "Pretendard-Medium.otf")),
    "semi": Font(os.path.join(FD, "Pretendard-SemiBold.otf")),
    "bold": Font(os.path.join(FD, "Pretendard-Bold.otf")),
    "display": Font(os.path.join(FD, "Geist-Bold.ttf")),
    "mono": Font(os.path.join(FD, "GeistMono-Medium.ttf")),
}


def measure(s, size, font="reg", ls=0.0):
    f = FONTS[font]
    return sum(g[1] for g in f.shape(s)) * size / f.upm + ls * max(len(s) - 1, 0)


# --------------------------------------------------------------- themes ----
T = {
    "light": dict(bg="#FFFFFF", card="#FFFFFF", border="#D8DEE4", fg="#1F2328", fg2="#424A53",
                  muted="#656D76", chip="#F6F8FA", chip_border="#E1E6EB", accent="#4F46E5", tint=0.10,
                  shadow=True, grid="#0F172A", grid_op=0.07,
                  blobs=[("#A5B4FC", 0.55), ("#99F6E4", 0.55), ("#F5D0FE", 0.50)],
                  orb=["#EEF2FF", "#A5B4FC", "#6366F1", "#3730A3"], ring="#6366F1", ring_op=0.30,
                  node2="#14B8A6", node3="#EC4899",
                  primary=("#1F2328", "#FFFFFF")),
    "dark": dict(bg="#0D1117", card="#151B23", border="#30363D", fg="#F0F6FC", fg2="#D1D9E0",
                 muted="#9198A1", chip="#212830", chip_border="#3D444D", accent="#A5B4FC", tint=0.16,
                 shadow=False, grid="#FFFFFF", grid_op=0.06,
                 blobs=[("#4F46E5", 0.45), ("#0891B2", 0.34), ("#A21CAF", 0.26)],
                 orb=["#E0E7FF", "#818CF8", "#4F46E5", "#1E1B4B"], ring="#A5B4FC", ring_op=0.28,
                 node2="#2DD4BF", node3="#F472B6",
                 primary=("#F0F6FC", "#0D1117")),
}
ACC = {"rose": ("#E11D48", "#FB7185"), "emerald": ("#059669", "#34D399"), "violet": ("#7C3AED", "#A78BFA"),
       "orange": ("#EA580C", "#FB923C"), "blue": ("#2563EB", "#60A5FA"), "cyan": ("#0891B2", "#22D3EE")}


def acc(name, theme):
    return ACC[name][0 if theme == "light" else 1]


# ------------------------------------------------------------------ doc ----
class Doc:
    def __init__(self, w, h, label):
        self.w, self.h, self.label = w, h, label
        self.defs, self.body, self.css = [], [], []
        self.glyph_ids = {}

    def _gid(self, fk, gid, d):
        k = (fk, gid)
        if k not in self.glyph_ids:
            self.glyph_ids[k] = f"gl{len(self.glyph_ids)}"
            self.defs.append(f'<path id="{self.glyph_ids[k]}" d="{d}"/>')
        return self.glyph_ids[k]

    def text(self, s, x, y, size, font, fill, anchor="start", ls=0.0):
        f = FONTS[font]
        sc = size / f.upm
        ls_u = ls / sc
        uses, pen = [], 0.0
        for gid, adv, xo, yo in f.shape(s):
            d = f.path(gid)
            if d:
                yattr = f' y="{yo}"' if yo else ""
                uses.append(f'<use href="#{self._gid(font, gid, d)}" x="{pen + xo:.0f}"{yattr}/>')
            pen += adv + ls_u
        width = (pen - (ls_u if s else 0)) * sc
        x0 = x - width / 2 if anchor == "middle" else x - width if anchor == "end" else x
        return (f'<g transform="translate({x0:.1f} {y:.1f}) scale({sc:.5f} {-sc:.5f})" fill="{fill}">'
                + "".join(uses) + "</g>"), width

    def add(self, *parts):
        self.body.extend(parts)

    def svg(self):
        css = f'<style>{"".join(self.css)}</style>' if self.css else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" role="img" aria-label="{self.label}"><title>{self.label}</title>{css}'
                f'<defs>{"".join(self.defs)}</defs>{"".join(self.body)}</svg>')

    def save(self, name):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write(self.svg())


def lucide(name, x, y, size, color, sw=2.0):
    els = ICONS["lucide"][name].replace("currentColor", color)
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({size / 24:.4f})" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{els}</g>')


def shadow_def(d, t):
    if t["shadow"]:
        d.defs.append('<filter id="sh" x="-5%" y="-5%" width="110%" height="120%"><feDropShadow dx="0" dy="1.5" '
                      'stdDeviation="2.5" flood-color="#1F2328" flood-opacity=".07"/></filter>')
        return ' filter="url(#sh)"'
    return ""


# -------------------------------------------------------------- buttons ----
def build_button(theme, slug, label, icon, primary):
    t = T[theme]
    H = 48
    tw = measure(label, 17, "semi")
    W = round(16 + 20 + 10 + tw + 12 + 14 + 16)
    d = Doc(W, H, label)
    if primary:
        bg, fg = t["primary"]
        d.add(f'<rect width="{W}" height="{H}" rx="12" fill="{bg}"/>')
        ic, arrow_op = fg, 0.7
    else:
        fg = t["fg"]
        d.add(f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="11.5" fill="{t["card"]}" '
              f'stroke="{t["border"]}" stroke-width="1.5"/>')
        ic, arrow_op = t["fg2"], 1
    d.add(lucide(icon, 16, 14, 20, ic))
    s, _ = d.text(label, 46, 30, 17, "semi", fg)
    d.add(s, f'<g opacity="{arrow_op}">' + lucide("arrow-up-right", W - 30, 17, 14,
                                                   fg if primary else t["muted"], 2.2) + "</g>")
    d.save(f"btn-{slug}-{theme}.svg")


# ------------------------------------------------------------- pipeline ----
STEPS = [("box", "장면 데이터", ["ProcTHOR 실내,", "SANPO 실외 보행"]),
         ("tags", "중요도 라벨", ["사람이 매긴 중요도로", "모델을 학습"]),
         ("sliders-horizontal", "예산 안에서 배분", ["제한된 해상도 안에서", "남길 정보를 선택"]),
         ("scan-eye", "표현과 평가", ["인공 시각으로 그리고", "행동 실험으로 검증"])]


def build_pipeline(theme):
    t = T[theme]
    W, M, GAP = 1200, 8, 34
    CW, CH = (W - 2 * M - 3 * GAP) / 4, 176
    H = CH + 2 * M
    d = Doc(W, H, "연구 흐름: " + " → ".join(f"{s[1]}({' '.join(s[2])})" for s in STEPS))
    f = shadow_def(d, t)
    for i, (icon, title, sub) in enumerate(STEPS):
        x0 = M + i * (CW + GAP)
        d.add(f'<rect x="{x0:.1f}" y="{M}" width="{CW:.1f}" height="{CH}" rx="16" fill="{t["card"]}" '
              f'stroke="{t["border"]}" stroke-width="1.3"{f}/>',
              f'<rect x="{x0 + 20:.1f}" y="{M + 20}" width="40" height="40" rx="11" fill="{t["accent"]}" '
              f'fill-opacity="{t["tint"]}"/>', lucide(icon, x0 + 30, M + 30, 20, t["accent"]))
        n, _ = d.text(f"{i + 1:02d}", x0 + CW - 20, M + 45, 15, "mono", t["muted"], "end")
        ti, tw = d.text(title, x0 + 20, M + 98, 23, "bold", t["fg"])
        assert tw < CW - 36, (title, tw)
        d.add(n, ti)
        for k, line in enumerate(sub):
            s_, w = d.text(line, x0 + 20, M + 130 + k * 25, 17, "reg", t["muted"])
            assert w < CW - 36, (line, w)
            d.add(s_)
        if i < len(STEPS) - 1:
            d.add(lucide("arrow-right", x0 + CW + GAP / 2 - 9, M + CH / 2 - 9, 18, t["muted"], 2))
    d.save(f"pipeline-{theme}.svg")


# ---------------------------------------------------------------- stack ----
# Names with a bundled brand icon get it; others (research tools) get an accent dot.
STACK = [("Research · AI", "brain", ["Python", "PyTorch", "OpenCV", "Hugging Face", "ProcTHOR", "DeepLabCut"]),
         ("Web · Cloud", "layers", ["React", "TypeScript", "Node.js", "Express", "MongoDB", "AWS", "Docker"]),
         ("Tools", "code-xml", ["Jupyter", "Gradio", "Linux", "Git", "Java"])]


def build_stack(theme):
    t = T[theme]
    W, M, LW, CH, GX, PAD = 1200, 30, 210, 42, 10, 26
    x_max = W - M
    rows, y = [], PAD
    for label, icon, names in STACK:  # lay out first to know the height
        x, gy0, placed = M + LW, y, []
        for name in names:
            w = 14 + 20 + 9 + measure(name, 16, "med") + 15
            assert x + w <= x_max, (label, name)  # one row per group keeps the grid tidy

            placed.append((name, x, y, w))
            x += w + GX
        rows.append((label, icon, gy0, placed))
        y += CH + PAD * 2
    H = y - PAD
    d = Doc(W, H, "Stack: " + " / ".join(f"{lb}: {', '.join(ns)}" for lb, _, ns in STACK))
    d.add(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="{t["card"]}" '
          f'stroke="{t["border"]}" stroke-width="1.5"/>')
    for k, (label, icon, gy0, placed) in enumerate(rows):
        if k:
            d.add(f'<line x1="{M}" x2="{W - M}" y1="{gy0 - PAD}" y2="{gy0 - PAD}" stroke="{t["border"]}"/>')
        d.add(lucide(icon, M, gy0 + 11, 20, t["accent"]))
        s_, _ = d.text(label, M + 30, gy0 + 27, 17, "semi", t["fg"])
        d.add(s_)
        for name, x, cy, w in placed:
            d.add(f'<rect x="{x:.1f}" y="{cy}" width="{w:.1f}" height="{CH}" rx="10" fill="{t["chip"]}" '
                  f'stroke="{t["chip_border"]}"/>')
            ic = ICONS["brands"].get(name)
            if ic:
                color = "#" + ic["hex"]
                lum = sum(wt * int(color[i:i + 2], 16) for wt, i in zip((0.2126, 0.7152, 0.0722), (1, 3, 5)))
                if theme == "dark" and lum < 70:
                    color = t["fg"]
                d.add(f'<path transform="translate({x + 14:.1f} {cy + 11}) scale({20 / 24:.4f})" '
                      f'd="{ic["path"]}" fill="{color}"/>')
            else:
                d.add(f'<circle cx="{x + 24:.1f}" cy="{cy + CH / 2}" r="5" fill="{t["node2"]}"/>')
            s_, _ = d.text(name, x + 43, cy + 27, 16, "med", t["fg"])
            d.add(s_)
    d.save(f"stack-{theme}.svg")


if __name__ == "__main__":
    for theme in ("light", "dark"):
        build_button(theme, "portfolio", "Portfolio", "globe", True)
        build_button(theme, "lab", "iNES Lab", "microscope", False)
        build_button(theme, "email", "tyui3024@icloud.com", "mail", False)
        build_pipeline(theme)
        build_stack(theme)
    print(len(os.listdir(OUT)), "files")
