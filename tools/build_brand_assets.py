#!/usr/bin/env python3
"""
XPhrase Generation v2.0.0 - brand asset builder.

Regenerates every image of docs/ from the vector sources in docs/brand/:
favicons, PWA icons (any + maskable), Apple touch icon, Open Graph / GitHub
social previews, the README banner and the PWA install screenshots.

Requirements (developer machine only - the site itself needs none of this):
    pip install pillow playwright && playwright install chromium
    rsvg-convert (librsvg)        ->  apt install librsvg2-bin
    Fonts Orbitron + Share Tech Mono (woff2), e.g. from npm:
        npm pack @fontsource/orbitron @fontsource/share-tech-mono

Usage:
    python tools/build_brand_assets.py --fonts /path/to/fonts [--chrome /usr/bin/google-chrome]
"""
import argparse
import base64
import io
import json
import os
import random
import subprocess
import sys

from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DOCS = os.path.join(ROOT, "docs")
BRAND = os.path.join(DOCS, "brand")
sys.path.insert(0, os.path.join(ROOT, "src"))

from xphrase import grammar  # noqa: E402

GREEN, NEON, CYAN, BG = "#00ff66", "#00ff00", "#00ffff", "#0a0a0a"

# ---------------------------------------------------------------------------
# Vector mark
# ---------------------------------------------------------------------------
BUBBLE = ("M152 104 H360 Q416 104 416 160 V298 Q416 354 360 354 H214 "
          "L146 414 Q136 422 138 408 L150 354 Q96 350 96 298 V160 Q96 104 152 104 Z")


def _defs(uid):
    return f'''<defs>
  <linearGradient id="{uid}-g1" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{NEON}"/></linearGradient>
  <linearGradient id="{uid}-g2" x1="1" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{NEON}"/><stop offset="1" stop-color="#00d455"/></linearGradient>
  <radialGradient id="{uid}-bg" cx="0.5" cy="0.38" r="0.75">
    <stop offset="0" stop-color="#0f2416"/><stop offset="0.55" stop-color="#07110a"/>
    <stop offset="1" stop-color="#030503"/></radialGradient>
  <filter id="{uid}-glow" x="-30%" y="-30%" width="160%" height="160%">
    <feGaussianBlur stdDeviation="9" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <pattern id="{uid}-grid" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M32 0H0V32" fill="none" stroke="{NEON}" stroke-opacity="0.07" stroke-width="1.5"/>
  </pattern>
</defs>'''


def _glyph(uid, glow=True, animate=True):
    anim = ('<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" '
            'dur="1.1s" repeatCount="indefinite"/>') if animate else ""
    f = f' filter="url(#{uid}-glow)"' if glow else ""
    return f'''<g{f}>
  <path d="{BUBBLE}" fill="none" stroke="url(#{uid}-g1)" stroke-width="22" stroke-linejoin="round"/>
  <line x1="180" y1="158" x2="304" y2="300" stroke="url(#{uid}-g2)" stroke-width="38" stroke-linecap="round"/>
  <line x1="304" y1="158" x2="180" y2="300" stroke="{BG}" stroke-width="60" stroke-linecap="round"/>
  <line x1="304" y1="158" x2="180" y2="300" stroke="{CYAN}" stroke-width="38" stroke-linecap="round"/>
  <rect x="332" y="276" width="50" height="24" rx="5" fill="{NEON}">{anim}</rect>
</g>'''


def mark_svg(size=512, uid="m", rounded=True, scale=1.0, transparent=False, animate=True):
    """Full mark: neon speech bubble, woven X (two languages crossing), CLI cursor."""
    r = 112 if rounded else 0
    t = (1 - scale) * 256
    bg = ""
    if not transparent:
        bg = (f'<rect width="512" height="512" rx="{r}" fill="url(#{uid}-bg)"/>'
              f'<rect width="512" height="512" rx="{r}" fill="url(#{uid}-grid)"/>')
        if rounded:
            bg += (f'<rect x="6" y="6" width="500" height="500" rx="{r - 6}" fill="none" '
                   f'stroke="{NEON}" stroke-opacity="0.35" stroke-width="4"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
            f'viewBox="0 0 512 512">\n<title>XPhrase Generation</title>\n{_defs(uid)}\n{bg}\n'
            f'<g transform="translate({t} {t}) scale({scale})">{_glyph(uid, animate=animate)}</g>\n</svg>\n')


def small_svg(size=32):
    """Pixel-friendly mark for 16-48 px: solid bubble, X and cursor knocked out."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 512 512">
<title>XPhrase Generation</title>
<defs>
  <linearGradient id="s-g" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{NEON}"/></linearGradient>
  <mask id="s-m"><rect width="512" height="512" fill="#fff"/>
    <path d="M130 112 L318 330 M318 112 L130 330" stroke="#000" stroke-width="70" stroke-linecap="round"/>
    <rect x="358" y="292" width="76" height="42" rx="8" fill="#000"/></mask>
</defs>
<path d="M96 24 H416 Q488 24 488 96 V348 Q488 420 416 420 H232 L118 500 Q100 512 104 490 L118 420 H96 Q24 420 24 348 V96 Q24 24 96 24 Z" fill="url(#s-g)" mask="url(#s-m)"/>
</svg>
'''


def svg_to_png(svg, size):
    out = subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size)],
                         input=svg.encode(), capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(out)).convert("RGBA")


def save_png(img, name, rgb=False):
    path = os.path.join(DOCS, name)
    (img.convert("RGB") if rgb else img).save(path, optimize=True)
    print("  %-32s %4dx%-4d %7.1f KB" % (name, img.width, img.height, os.path.getsize(path) / 1024))


# ---------------------------------------------------------------------------
# HTML-rendered artwork (Open Graph, banner, screenshots)
# ---------------------------------------------------------------------------
def font_css(font_dir):
    def face(family, weight, filename):
        for dirpath, _dirs, files in os.walk(font_dir):
            if filename in files:
                data = base64.b64encode(open(os.path.join(dirpath, filename), "rb").read()).decode()
                return (f"@font-face{{font-family:'{family}';font-weight:{weight};"
                        f"src:url(data:font/woff2;base64,{data}) format('woff2');}}")
        raise SystemExit("font %s not found under %s" % (filename, font_dir))
    return "".join([face("Orbitron", 400, "orbitron-latin-400-normal.woff2"),
                    face("Orbitron", 700, "orbitron-latin-700-normal.woff2"),
                    face("Orbitron", 900, "orbitron-latin-900-normal.woff2"),
                    face("Share Tech Mono", 400, "share-tech-mono-latin-400-normal.woff2")])


def matrix_rain(width, height, seed, density=0.55):
    rng = random.Random(seed)
    chars = "abcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()_+-=[]{}|;:,.<>?~ÄÖÜßçãõé"
    cols, out = width // 22, []
    for c in range(cols):
        if rng.random() > density:
            continue
        top = rng.randint(-300, height)
        length = rng.randint(4, 18)
        for k in range(length):
            y = top + k * 24
            if 0 <= y < height:
                op = 0.04 + 0.22 * (k / length) ** 2
                out.append(f'<span style="left:{c * 22 + 4}px;top:{y}px;opacity:{op:.2f}">'
                           f'{rng.choice(chars)}</span>')
    return "".join(out)


def card_html(width, height, fonts, sample, banner=False):
    mark = mark_svg(512, uid="c", animate=False)
    big = height * (0.62 if banner else 0.46)
    rows = "".join(
        f'<div class="row"><b class="{lang}">{lang.upper()}</b><span>{text}</span></div>'
        for lang, text in sample.items())
    stats = ("%s sentences / language · %.2f bits each · CSPRNG · v2.0.0"
             % (format(grammar.TOTAL_SENTENCES, ","), grammar.BITS_PER_SENTENCE))
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{fonts}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{width}px;height:{height}px;overflow:hidden;background:
 radial-gradient(ellipse at 22% 45%,#0d2a16 0,#050805 55%,#020302 100%);color:#e0e0e0;
 font-family:'Share Tech Mono',monospace;position:relative}}
.rain span{{position:absolute;color:{NEON};font-size:18px;text-shadow:0 0 6px {NEON}}}
.scan{{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0 2px,transparent 2px 4px)}}
.frame{{position:absolute;inset:{18 if banner else 22}px;border:1px solid rgba(0,255,0,.35);border-radius:18px;
 box-shadow:inset 0 0 40px rgba(0,255,0,.08),0 0 24px rgba(0,255,255,.10)}}
.wrap{{position:absolute;inset:0;display:flex;align-items:center;gap:{48 if banner else 54}px;
 padding:0 {60 if banner else 70}px}}
.mark{{width:{big}px;height:{big}px;flex:none;filter:drop-shadow(0 0 30px rgba(0,255,120,.45))}}
.mark svg{{width:100%;height:100%}}
h1{{font-family:Orbitron;font-weight:900;font-size:{92 if banner else 100}px;letter-spacing:.04em;line-height:1;
 color:{NEON};text-shadow:0 0 12px rgba(0,255,0,.8),0 0 42px rgba(0,255,0,.45),4px 0 0 rgba(0,255,255,.35),-4px 0 0 rgba(255,0,60,.25)}}
h2{{font-family:Orbitron;font-weight:700;font-size:{24 if banner else 28}px;letter-spacing:.42em;color:{CYAN};
 margin:{10 if banner else 14}px 0 {16 if banner else 26}px;text-shadow:0 0 14px rgba(0,255,255,.6)}}
.tag{{font-size:{22 if banner else 25}px;color:#cfe;margin-bottom:{14 if banner else 26}px}}
.row{{display:flex;gap:14px;align-items:baseline;font-size:{19 if banner else 21}px;white-space:nowrap;margin:{6 if banner else 9}px 0;color:#f2fff6}}
.row b{{font-family:Orbitron;font-size:{13 if banner else 15}px;padding:4px 8px;border-radius:5px;color:#000;flex:none}}
.pt{{background:{NEON}}} .en{{background:{CYAN}}} .de{{background:#ffcc00}}
.foot{{position:absolute;left:{60 if banner else 70}px;right:{60 if banner else 70}px;bottom:{32 if banner else 44}px;
 display:flex;justify-content:space-between;font-size:{15 if banner else 18}px;color:rgba(0,255,255,.75)}}
.foot i{{font-style:normal;color:{NEON}}}
</style></head><body>
<div class="rain">{matrix_rain(width, height, seed=width)}</div><div class="scan"></div><div class="frame"></div>
<div class="wrap"><div class="mark">{mark}</div><div>
<h1>XPHRASE</h1><h2>GENERATION</h2>
<div class="tag">Meaningful phrases in Portuguese, English &amp; German</div>{rows}</div></div>
<div class="foot"><span>{stats}</span><i>xphrase.gerivan.me</i></div>
</body></html>'''


def render_html(page, html, width, height, name):
    page.set_viewport_size({"width": width, "height": height})
    page.set_content(html)
    page.wait_for_timeout(300)
    png = page.screenshot(type="png")
    save_png(Image.open(io.BytesIO(png)), name, rgb=True)


def screenshots(browser, fonts):
    """Real screenshots of xphrase.html for the PWA install dialog."""
    css = fonts.encode()

    def shoot(width, height, scale, name, anchor):
        # bypass_csp: the page's CSP only allows Google-hosted fonts; here the same
        # fonts are injected locally so the capture matches production.
        ctx = browser.new_context(viewport={"width": width, "height": height},
                                  device_scale_factor=scale, bypass_csp=True)
        page = ctx.new_page()
        page.route("**/fonts.googleapis.com/**",
                   lambda r: r.fulfill(status=200, content_type="text/css", body=css))
        page.route("**/fonts.gstatic.com/**", lambda r: r.abort())
        page.route("https://xphrase.gerivan.me/**", lambda r: r.abort())
        page.goto("file://" + os.path.join(DOCS, "xphrase.html"))
        page.wait_for_timeout(600)
        page.select_option("#langSelect", "all")
        page.click("#generateBtn")
        page.evaluate("document.fonts.ready")
        page.evaluate("(a) => document.querySelector(a).scrollIntoView({block: 'start'})", anchor)
        page.wait_for_timeout(1200)
        img = Image.open(io.BytesIO(page.screenshot(type="png")))
        save_png(img, name, rgb=True)
        ctx.close()

    shoot(1280, 800, 1, "screenshot-wide.png", ".features")
    shoot(390, 844, 2, "screenshot-narrow.png", "#generateBtn")


# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fonts", required=True, help="folder containing the woff2 fonts")
    ap.add_argument("--chrome", default=None, help="Chrome/Chromium executable (optional)")
    args = ap.parse_args()

    os.makedirs(BRAND, exist_ok=True)
    print("Vector sources")
    for name, svg in [("brand/xphrase-mark.svg", mark_svg()),
                      ("brand/xphrase-mark-transparent.svg", mark_svg(transparent=True)),
                      ("brand/xphrase-mark-small.svg", small_svg(512)),
                      ("favicon.svg", small_svg(32))]:
        with open(os.path.join(DOCS, name), "w", encoding="utf-8") as fh:
            fh.write(svg)
        print("  %s" % name)

    print("Icons")
    static = mark_svg(animate=False)
    icon512 = svg_to_png(static, 512)
    save_png(icon512, "icon-512.png")
    save_png(svg_to_png(static, 192), "icon-192.png")
    save_png(svg_to_png(static, 96), "favicon-96x96.png")
    maskable = mark_svg(rounded=False, scale=0.8, animate=False)
    save_png(svg_to_png(maskable, 512), "icon-maskable-512.png", rgb=True)
    save_png(svg_to_png(maskable, 192), "icon-maskable-192.png", rgb=True)
    save_png(svg_to_png(mark_svg(rounded=False, scale=0.9, animate=False), 180),
             "apple-touch-icon.png", rgb=True)

    # Multi-resolution ICO: pixel-tuned art up to 48 px, full mark above.
    sizes = [16, 24, 32, 48, 64, 128, 256]
    frames = [svg_to_png(small_svg(), s) if s <= 48 else svg_to_png(static, s) for s in sizes]
    ico = os.path.join(DOCS, "favicon.ico")
    frames[-1].save(ico, format="ICO", sizes=[(s, s) for s in sizes], append_images=frames[:-1])
    print("  %-32s %s  %7.1f KB" % ("favicon.ico", "+".join(map(str, sizes)),
                                     os.path.getsize(ico) / 1024))

    print("Social cards, banner and screenshots")
    from playwright.sync_api import sync_playwright
    fonts = font_css(args.fonts)
    idx = grammar.encode("begins_with", {"adj": "great", "z": "discovery", "w": "question"})
    idx2 = grammar.encode("no_barrier", {"x": "internet", "y": "distance"})
    sample = {"pt": grammar.realize(idx, "pt"), "en": grammar.realize(idx2, "en"),
              "de": grammar.realize(grammar.encode("maxim_personal", {"form": "without", "x": "effort",
                                                                      "y": "success"}), "de")}
    with sync_playwright() as p:
        launch = {"args": ["--no-sandbox"]}
        if args.chrome:
            launch["executable_path"] = args.chrome
        browser = p.chromium.launch(**launch)
        page = browser.new_page()
        render_html(page, card_html(1200, 630, fonts, sample), 1200, 630, "og-image.png")
        render_html(page, card_html(1280, 640, fonts, sample), 1280, 640, "github-social-preview.png")
        render_html(page, card_html(1280, 400, fonts, sample, banner=True), 1280, 400,
                    "xphrase-banner.png")
        screenshots(browser, fonts)
        browser.close()

    manifest_check = json.load(open(os.path.join(DOCS, "site.webmanifest"), encoding="utf-8"))
    for icon in manifest_check.get("icons", []) + manifest_check.get("screenshots", []):
        if icon["sizes"] == "any":
            continue
        path = os.path.join(DOCS, icon["src"].lstrip("/"))
        w, h = Image.open(path).size
        assert icon["sizes"] == "%dx%d" % (w, h), (icon["src"], icon["sizes"], w, h)
    print("site.webmanifest: every declared size matches the real image")


if __name__ == "__main__":
    main()
