"""Banner promoting the ebook The SKA Protocol, for the top of the README of the SKA-Protocol
repository. Same type and colours as the cover; on the template of the banners of the two other
books of the series (AI-Agent-Textbook/banner, AI-Agent-Farm-Textbook/banner).

  python3 banner/make_banner.py            ->  banner/ska-protocol-banner.svg
  python3 banner/make_banner.py --render   ->  also the .png and the .jpg (needs resvg-py, fonttools, brotli, Pillow)
  or: rsvg-convert -w 2400 -h 720 banner/ska-protocol-banner.svg -o banner/ska-protocol-banner.png

The fonts (JetBrains Mono, Inter; SIL OFL) are embedded from cover/fonts/.
"""
import base64, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
W, H = 2400, 720
BG, FG, MUTED, AMBER, LINE = "#262626", "#e9ebef", "#b4b4b4", "#f0a83a", "rgba(255,255,255,.12)"
MONO = "JetBrains Mono"
STATUS = "Available on Kindle"          # the one line to change


def font_faces(root):
    """@font-face rules embedding the cover's fonts, so the SVG renders the same everywhere."""
    faces = ""
    for fam, w, f in [("JetBrains Mono", 400, "jetbrains-mono-400"), ("JetBrains Mono", 600, "jetbrains-mono-600"),
                      ("JetBrains Mono", 700, "jetbrains-mono-700"), ("Inter", 400, "inter-400")]:
        data = base64.b64encode((root / "cover" / "fonts" / (f + ".woff2")).read_bytes()).decode()
        faces += f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{data}) format('woff2')}}"
    return faces


cover = base64.b64encode((ROOT / "cover/cover.jpg").read_bytes()).decode()
ch = H - 80                              # cover height, 40 px margins
cw = ch * 1600 / 2560
LX = 40 + cw + 90                        # left edge of the text block
RX = W - 90

steps = ""
for k, (num, name, desc) in enumerate([("01", "THE PROTOCOL", "the design, from the paper"),
                                       ("02", "THE SCRIPTS", "the repository, file by file")]):
    x = LX + k * 660
    steps += (f"<text x='{x}' y='508' font-family='{MONO}' font-weight='600' font-size='27' letter-spacing='4' fill='{AMBER}'>{num} / {name}</text>"
              f"<text x='{x}' y='550' font-family='{MONO}' font-size='25' fill='{MUTED}'>{desc}</text>")

svg = f"""<svg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>
<style>{font_faces(ROOT)}text{{font-variant-ligatures:none;font-feature-settings:'calt' 0,'liga' 0}}</style>
<defs><radialGradient id='glow' cx='0.85' cy='0.1' r='0.9'>
  <stop offset='0' stop-color='{AMBER}' stop-opacity='0.10'/><stop offset='0.6' stop-color='{AMBER}' stop-opacity='0'/></radialGradient></defs>
<rect width='{W}' height='{H}' fill='{BG}'/>
<rect width='{W}' height='{H}' fill='url(#glow)'/>
<rect x='36' y='36' width='{cw + 8:.0f}' height='{ch + 8}' fill='none' stroke='{LINE}' stroke-width='2'/>
<image x='40' y='40' width='{cw:.0f}' height='{ch}' xlink:href='data:image/jpeg;base64,{cover}' href='data:image/jpeg;base64,{cover}'/>
<text x='{LX}' y='112' font-family='{MONO}' font-weight='600' font-size='27' letter-spacing='5' fill='{AMBER}'>THE BOOK · AI AGENT FARM · THE RESEARCH</text>
<text x='{LX - 3}' y='248' font-family='{MONO}' font-weight='700' font-size='92' letter-spacing='-4' fill='#ffffff'>The <tspan fill='{AMBER}'>SKA</tspan> Protocol</text>
<text x='{LX}' y='334' font-family='{MONO}' font-weight='600' font-size='48' fill='{FG}'>Structured Knowledge Accumulation</text>
<text x='{LX}' y='412' font-family='Inter' font-size='36' fill='{MUTED}'>for Research Laboratories.</text>
{steps}
<line x1='{LX}' y1='598' x2='{RX}' y2='598' stroke='{LINE}' stroke-width='2'/>
<text x='{LX}' y='658' font-family='{MONO}' font-size='32' fill='{FG}'><tspan fill='{AMBER}' font-weight='700'>$</tspan> {STATUS}</text>
<text x='{RX}' y='658' text-anchor='end' font-family='{MONO}' font-weight='700' font-size='32' fill='{FG}'>Dr. Bouarfa Mahi</text>
</svg>"""

out = ROOT / "banner" / "ska-protocol-banner.svg"
out.write_text(svg)
print("wrote banner/ska-protocol-banner.svg")

if "--render" in sys.argv:
    # resvg does not read the embedded woff2 fonts: give it the same fonts as TTF files.
    import io, tempfile
    import resvg_py
    from fontTools.ttLib import TTFont
    from PIL import Image

    with tempfile.TemporaryDirectory() as tmp:
        ttf = []
        for w in sorted((ROOT / "cover" / "fonts").glob("*.woff2")):
            font = TTFont(str(w)); font.flavor = None
            p = pathlib.Path(tmp) / (w.stem + ".ttf"); font.save(str(p)); ttf.append(str(p))
        png = bytes(resvg_py.svg_to_bytes(svg_string=svg, width=W, height=H, font_files=ttf, skip_system_fonts=True))
    out.with_suffix(".png").write_bytes(png)
    Image.open(io.BytesIO(png)).convert("RGB").save(out.with_suffix(".jpg"), quality=92)
    print("wrote banner/ska-protocol-banner.png and .jpg")
