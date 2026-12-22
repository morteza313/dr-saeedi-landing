#!/usr/bin/env python3
"""Fold index.html and everything it loads into one HTML file that can be sent on its own.

    python3 tools/build-single.py              writes dist/masoud-saeedi.html
    python3 tools/build-single.py some/file    writes there instead

The images and fonts go in as data: URIs, so the result opens from a mail or a
messaging app with no folder beside it and no network. Needs only the standard library.
"""
import base64
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist" / "masoud-saeedi.html"
MIME = {".webp": "image/webp", ".woff2": "font/woff2", ".png": "image/png",
        ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml"}
FONT_NOTE = ("/* Estedad (Amin Abedi) and Bodoni Moda (Owen Earl) are served from this folder "
             "under the SIL Open Font License. */")


def data_uri(match):
    path = ROOT / match.group(0)
    return "data:%s;base64,%s" % (MIME[path.suffix], base64.b64encode(path.read_bytes()).decode("ascii"))


def licence_note():
    """The fonts travel inside the file, so their notices and licence travel with them."""
    texts = [(ROOT / "assets/fonts" / name).read_text("utf-8").strip()
             for name in ("Estedad-LICENSE.txt", "BodoniModa-LICENSE.txt")]
    notices = [t.split(")", 1)[0] + ")" for t in texts]
    licence = texts[0].split("\n", 1)[1].strip()
    note = "Fonts embedded in this file:\n  %s\n  %s\n\n%s" % (notices[0], notices[1], licence)
    assert "-->" not in note
    return "<!--\n%s\n-->\n" % note


html = (ROOT / "index.html").read_text("utf-8")

# a lone file has nothing to preload and no address to give a share image
html, dropped_preload = re.subn(r'<link rel="preload"[^>]*>\n', "", html)
html, dropped_og = re.subn(r'<meta property="og:image"[^>]*>\n', "", html)
assert FONT_NOTE in html, "the font note in index.html changed; update FONT_NOTE"
html = html.replace(FONT_NOTE, "/* Estedad and Bodoni Moda are embedded below under the SIL Open Font License; "
                               "the notices are at the end of this file. */")
html, inlined = re.subn(r"assets/[\w./-]+\.(?:webp|woff2|png|jpe?g|svg)", data_uri, html)
html = html.replace("</body>", licence_note() + "</body>")

# nothing may still point outside the file
loose = re.findall(r'(?:src|href)="(?!data:|#|mailto:)[^"]*"', html)
loose += re.findall(r"url\((?![\"']?(?:data:|#|%23))[^)]*\)", html)
if loose:
    sys.exit("still loads from outside the file: %s" % ", ".join(sorted(set(loose))[:8]))

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, "utf-8")
print("%s  %.2f MB, %d files folded in" % (OUT, OUT.stat().st_size / 1e6, inlined))
