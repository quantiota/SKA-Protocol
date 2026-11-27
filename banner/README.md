# Book banner

Banner promoting the ebook *The SKA Protocol: Structured Knowledge Accumulation for Research Laboratories*, for the top of the README of the SKA-Protocol repository.

![Book banner](ska-protocol-banner.jpg)

## Files

| File | Content |
|---|---|
| `make_banner.py` | builds the banner from `cover/cover.jpg`, in the cover's type and colours (template: the banners of the two other books of the series) |
| `ska-protocol-banner.jpg` | the banner, 2400 × 720 px (10:3), JPG |
| `ska-protocol-banner.png` | the same, PNG |
| `ska-protocol-banner.svg` | the source, written by `make_banner.py` |

Layout: the cover on the left; on the right the line "THE BOOK · AI AGENT FARM · THE RESEARCH" (the line of the cover), the title, "Structured Knowledge Accumulation", "for Research Laboratories.", the two parts (The Protocol, The Scripts), and "Available on Kindle" with the author's name.

Rebuild, from `SKA-Protocol-Textbook/`:

```bash
python3 banner/make_banner.py --render
```

`--render` writes the PNG and the JPG as well; it needs the Python packages `resvg-py`, `fonttools`, `brotli` and `Pillow`. Without it, only the SVG is written, and `rsvg-convert -w 2400 -h 720 banner/ska-protocol-banner.svg -o banner/ska-protocol-banner.png` does the same where that tool is installed. The fonts are in `cover/fonts/`.

The status line is the variable `STATUS` at the top of the script.

## Snippet for the README

At the very top, above the title, with the book's Amazon link (ASIN B0HS5ZJHJG):

```markdown
<p align="center">
  <a href="https://www.amazon.com/dp/B0HS5ZJHJG"><img src="banner/ska-protocol-banner.png" alt="The SKA Protocol — Structured Knowledge Accumulation for Research Laboratories" width="100%"></a>
</p>
<p align="center">The book of the SKA Protocol · <a href="https://www.amazon.com/dp/B0HS5ZJHJG">Get it on Kindle</a></p>
```

For the snippet to work, the folder `banner/` with `ska-protocol-banner.png` goes into the SKA-Protocol repository.
