"""Generate the Respawn brand assets: logo, app icons, UI icons and banners.

Text is converted to outlines so every SVG renders the same everywhere.
Run: python3 scripts/build_brand.py   (needs fontTools and rsvg-convert)
"""
from __future__ import annotations

import math
import os
import shutil
import subprocess
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "brand"

def find_font(env: str, family: str) -> str:
    """Font file from an environment variable, else from fontconfig (fc-match)."""
    path = os.environ.get(env)
    if not path and shutil.which("fc-match"):
        out = subprocess.run(["fc-match", "-f", "%{file}", family], capture_output=True, text=True)
        path = out.stdout.strip()
    if not path or not Path(path).exists():
        raise SystemExit(f"Font '{family}' not found. Install it or set {env}=/path/to/font file.")
    return path


DISPLAY = find_font("RESPAWN_DISPLAY_FONT", "Archivo Black")
BODY = find_font("RESPAWN_BODY_FONT", "Inter:medium")

# Palette (keep in sync with brand/tokens.json)
INK = "#111214"
PAPER = "#FFFFFF"
SPAWN = "#FF4D1F"
NIGHT = "#0E0F11"
MIST = "#A3A5AB"
DAWN = "#FFE6DB"


# ---------- text to outlines ----------
class Font:
    def __init__(self, path: str):
        self.f = TTFont(path)
        self.gs = self.f.getGlyphSet()
        self.cmap = self.f.getBestCmap()
        self.upm = self.f["head"].unitsPerEm
        self.hmtx = self.f["hmtx"]

    def width(self, text: str, size: float, track: float = 0) -> float:
        s = size / self.upm
        w = 0.0
        for ch in text:
            g = self.cmap[ord(ch)]
            w += self.hmtx[g][0] * s + track * size
        return w - track * size

    def path(self, text: str, x: float, y: float, size: float, track: float = 0) -> str:
        """SVG path data for text with its baseline at (x, y)."""
        s = size / self.upm
        out = []
        for ch in text:
            g = self.cmap[ord(ch)]
            pen = SVGPathPen(self.gs)
            self.gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, y)))
            d = pen.getCommands()
            if d:
                out.append(d)
            x += self.hmtx[g][0] * s + track * size
        return " ".join(out)


DISP = Font(DISPLAY)
SANS = Font(BODY)


# ---------- the mark ----------
def mark(cx: float, cy: float, size: float, ring: str, dot: str) -> str:
    """Open ring (the loop) with a dot breaking out through the gap at the top.

    Drawn in a 100-unit box; (cx, cy) is the box's top-left corner.
    """
    k = size / 100
    rcx, rcy, r, sw = 50, 57, 30, 14
    gap = 38  # degrees each side of 12 o'clock

    def pt(deg: float) -> tuple[float, float]:
        a = math.radians(deg)
        return rcx + r * math.sin(a), rcy - r * math.cos(a)

    x1, y1 = pt(gap)
    x2, y2 = pt(360 - gap)
    arc = f"M{x1:.2f} {y1:.2f} A{r} {r} 0 1 1 {x2:.2f} {y2:.2f}"
    return (
        f'<g transform="translate({cx:.2f} {cy:.2f}) scale({k:.4f})">'
        f'<path d="{arc}" fill="none" stroke="{ring}" stroke-width="{sw}" stroke-linecap="round"/>'
        f'<circle cx="50" cy="15" r="10.5" fill="{dot}"/></g>'
    )


def svg(w: float, h: float, body: str, title: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" '
        f'width="{w:g}" height="{h:g}" role="img" aria-label="{title}">'
        f"<title>{title}</title>{body}</svg>\n"
    )


def write(path: Path, content: str, png: list[tuple[str, int]] | None = None) -> None:
    if png and not shutil.which("rsvg-convert"):
        raise SystemExit("rsvg-convert not found. On a Mac: brew install librsvg")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
    for name, width in png or []:
        subprocess.run(
            ["rsvg-convert", "-w", str(width), "-o", str(path.parent / name), str(path)],
            check=True,
        )


WORD = "respawn"
TRACK = -0.02


def logo_horizontal(ring: str, dot: str, word: str) -> str:
    size = 100  # font size
    m = 96  # mark size
    gap = 22
    ww = DISP.width(WORD, size, TRACK)
    h = 110
    base = 78  # baseline: x-height sits beside the ring
    body = mark(0, 7, m, ring, dot)
    body += f'<path d="{DISP.path(WORD, m + gap, base, size, TRACK)}" fill="{word}"/>'
    return svg(m + gap + ww, h, body, "Respawn")


def logo_stacked(ring: str, dot: str, word: str) -> str:
    size = 64
    ww = DISP.width(WORD, size, TRACK)
    w = max(ww, 120) + 8
    m = 120
    body = mark((w - m) / 2, 0, m, ring, dot)
    body += f'<path d="{DISP.path(WORD, (w - ww) / 2, m + 64, size, TRACK)}" fill="{word}"/>'
    return svg(w, m + 84, body, "Respawn")


def app_icon(bg: str, ring: str, dot: str) -> str:
    s = 1024
    body = f'<rect width="{s}" height="{s}" rx="228" fill="{bg}"/>' + mark(212, 200, 600, ring, dot)
    return svg(s, s, body, "Respawn app icon")


def favicon() -> str:
    # Heavier ring and bigger dot so it holds up at 16px.
    body = f'<rect width="64" height="64" rx="14" fill="{INK}"/>'
    body += (
        '<path d="M43.6 22.3 A17 17 0 1 1 20.4 22.3" fill="none" stroke="#fff" '
        'stroke-width="9" stroke-linecap="round"/>'
        f'<circle cx="32" cy="14" r="7.5" fill="{SPAWN}"/>'
    )
    return svg(64, 64, body, "Respawn")


# ---------- UI icons (24px grid, 2px stroke, round) ----------
ICONS: dict[str, str] = {
    "prep": '<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4 6l1 1 2-2M4 12l1 1 2-2M4 18l1 1 2-2"/>',
    "morning": '<path d="M3 18h18M7 18a5 5 0 0 1 10 0"/><path d="M12 8V5M5.6 11.6 4 10M18.4 11.6 20 10"/>',
    "day": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>',
    "evening": '<path d="M19 14.5A7.5 7.5 0 0 1 9.5 5a7.5 7.5 0 1 0 9.5 9.5z"/>',
    "game": '<path d="M5 21V4M5 4h12l-2.5 4L17 12H5"/>',
    "boss": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1" fill="currentColor"/>',
    "quest": '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M8.5 12.2l2.4 2.4 4.6-5"/>',
    "loop": '<path d="M19 9a7.5 7.5 0 0 0-13.4-1.5M5 15a7.5 7.5 0 0 0 13.4 1.5"/><path d="M5.6 3.5v4h4M18.4 20.5v-4h-4"/>',
    "streak": '<path d="M12 21c4 0 6.5-2.6 6.5-6.2 0-3.6-2.6-5.6-3.8-8.8-1.4 2-2.3 3-3.7 3.5C11 7 10 5 9 3c-2 3-3.5 6.4-3.5 11.8C5.5 18.4 8 21 12 21z"/>',
    "reminder": '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20.5a2 2 0 0 0 4 0"/>',
    "vision": '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
    "anti-vision": '<path d="M2.5 12S6 5.5 12 5.5c1.6 0 3 .4 4.2 1.1M21.5 12s-3.5 6.5-9.5 6.5c-1.6 0-3-.4-4.2-1.1"/><path d="M4 20 20 4"/>',
    "write": '<path d="M4 20h4L19.5 8.5a2.8 2.8 0 0 0-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
    "respawn": '<path d="M16.6 7.7A7 7 0 1 1 7.4 7.7"/><circle cx="12" cy="4" r="1.8" fill="currentColor" stroke="none"/>',
}


def icon(name: str, body: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" '
        'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
        f'stroke-linejoin="round" aria-hidden="true">{body}</svg>\n'
    )


# ---------- banners ----------
def text(font: Font, s: str, x: float, y: float, size: float, fill: str, track: float = 0) -> str:
    return f'<path d="{font.path(s, x, y, size, track)}" fill="{fill}"/>'


def big_ring(cx: float, cy: float, r: float, sw: float, gap: float = 38) -> str:
    def pt(deg: float) -> tuple[float, float]:
        a = math.radians(deg)
        return cx + r * math.sin(a), cy - r * math.cos(a)

    x1, y1 = pt(gap)
    x2, y2 = pt(360 - gap)
    d = f"M{x1:.1f} {y1:.1f} A{r} {r} 0 1 1 {x2:.1f} {y2:.1f}"
    dot_r = sw * 0.75
    dy = cy - r - sw * 2.05
    return (
        f'<path d="{d}" fill="none" stroke="#24262B" stroke-width="{sw}" stroke-linecap="round"/>'
        f'<circle cx="{cx}" cy="{dy:.1f}" r="{dot_r:.1f}" fill="{SPAWN}"/>'
    )


def small_logo(x: float, y: float, h: float) -> str:
    size = h
    out = mark(x, y - h * 0.86, h * 0.95, PAPER, SPAWN)
    out += text(DISP, WORD, x + h * 1.15, y, size * 0.9, PAPER, TRACK)
    return out


HEAD = "Break the loop."
SUB1 = "A one-day reset for the life"
SUB2 = "you actually want."


def banner(w: int, h: int, layout: str) -> str:
    body = f'<rect width="{w}" height="{h}" fill="{NIGHT}"/>'
    if layout == "og":  # 1200x630
        body += big_ring(1060, 430, 170, 70)
        body += small_logo(80, 130, 48)
        body += text(DISP, HEAD, 80, 360, 92, PAPER, -0.02)
        body += text(SANS, SUB1, 82, 440, 36, MIST)
        body += text(SANS, SUB2, 82, 488, 36, MIST)
    elif layout == "square":  # 1080x1080
        body += big_ring(860, 940, 190, 74)
        body += small_logo(90, 150, 52)
        body += text(DISP, "Break", 90, 400, 130, PAPER, -0.02)
        body += text(DISP, "the loop.", 90, 540, 130, PAPER, -0.02)
        body += text(SANS, SUB1, 94, 650, 40, MIST)
        body += text(SANS, SUB2, 94, 704, 40, MIST)
    elif layout == "story":  # 1080x1920
        body += big_ring(540, 1620, 280, 104)
        body += small_logo(90, 230, 56)
        body += text(DISP, "Break", 90, 560, 180, PAPER, -0.02)
        body += text(DISP, "the loop.", 90, 740, 180, PAPER, -0.02)
        body += text(SANS, SUB1, 94, 870, 46, MIST)
        body += text(SANS, SUB2, 94, 932, 46, MIST)
    elif layout == "header":  # 1500x500
        body += big_ring(1240, 300, 140, 56)
        body += small_logo(90, 150, 44)
        body += text(DISP, HEAD, 90, 300, 84, PAPER, -0.02)
        body += text(SANS, SUB1 + " " + SUB2, 92, 370, 32, MIST)
    return svg(w, h, body, "Respawn: Break the loop.")


def main() -> None:
    L = BRAND / "logo"
    write(L / "respawn-mark.svg", svg(100, 100, mark(0, 0, 100, INK, SPAWN), "Respawn"),
          [("respawn-mark-512.png", 512)])
    write(L / "respawn-mark-white.svg", svg(100, 100, mark(0, 0, 100, PAPER, SPAWN), "Respawn"))
    write(L / "respawn-mark-mono.svg", svg(100, 100, mark(0, 0, 100, INK, INK), "Respawn"))
    write(L / "respawn-logo.svg", logo_horizontal(INK, SPAWN, INK), [("respawn-logo-1200.png", 1200)])
    write(L / "respawn-logo-white.svg", logo_horizontal(PAPER, SPAWN, PAPER),
          [("respawn-logo-white-1200.png", 1200)])
    write(L / "respawn-logo-stacked.svg", logo_stacked(INK, SPAWN, INK))

    A = BRAND / "app-icon"
    write(A / "app-icon.svg", app_icon(INK, PAPER, SPAWN),
          [("app-icon-1024.png", 1024), ("app-icon-512.png", 512), ("app-icon-192.png", 192),
           ("apple-touch-icon-180.png", 180)])
    write(A / "app-icon-spawn.svg", app_icon(SPAWN, INK, PAPER), [("app-icon-spawn-1024.png", 1024)])
    write(A / "favicon.svg", favicon(), [("favicon-32.png", 32), ("favicon-16.png", 16)])

    for name, body in ICONS.items():
        write(BRAND / "icons" / f"{name}.svg", icon(name, body))

    B = BRAND / "banners"
    write(B / "og-1200x630.svg", banner(1200, 630, "og"), [("og-1200x630.png", 1200)])
    write(B / "instagram-post-1080.svg", banner(1080, 1080, "square"), [("instagram-post-1080.png", 1080)])
    write(B / "instagram-story-1080x1920.svg", banner(1080, 1920, "story"),
          [("instagram-story-1080x1920.png", 1080)])
    write(B / "x-header-1500x500.svg", banner(1500, 500, "header"), [("x-header-1500x500.png", 1500)])


if __name__ == "__main__":
    main()
