# Masoud Saeedi landing page

A one-page personal site for a brand consultant and marketing strategist, in Farsi with English set beside it.

The page is one sheet of paper with one hand-drawn ink line on it. The line starts at the tip of the tie in the portrait, is drawn as the reader scrolls, and ends in the circle of the M/S seal. Whatever the line has reached is inked: thin grey words turn heavy and black, grey photographs take colour.

## Files

- `index.html` holds the markup, styles and script. The site itself needs no build step.
- `assets/img/` holds the portrait drawings, watercolours and photographs, already cut out and sized for the page.
- `assets/fonts/` holds Estedad and Bodoni Moda with their SIL Open Font License texts. Nothing is loaded from another server.
- `tools/build-single.py` folds the page, its images and its fonts into `dist/masoud-saeedi.html`.
- `dist/masoud-saeedi.html` is that one-file copy, for sending by mail or messenger. It is generated, so change `index.html` and build again rather than editing it.

## Run it

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## One file to send

```bash
python3 tools/build-single.py
```

This writes `dist/masoud-saeedi.html` (about 2.4 MB) with every image and font inside it as a `data:` URI. It opens by double-click with no folder beside it and no network. The script needs only Python's standard library and stops if anything in the result would still load from outside the file.

## How the line is routed

Every empty `<i class="wp" data-wp>` in the markup is a waypoint. The script joins the waypoints from top to bottom, so the route is set by where CSS places them: `--tx` is the line's usual position (the centre on wide screens, the right margin on phones) and `.wp-rail` moves it to the side. Add `data-node` to a waypoint to draw a stop on the line. Add `data-ink` to any element that should be inked when the line reaches it.

The places where the line turns are custom properties on `:root` (`--pack-out`, `--work-in`, `--work-out`, `--contact-in`, `--seal`, `--seal-gap`). Move a turn by changing the property, not the waypoint rule, because the no-script version reads the same numbers.

## Without scripts

Mail and messaging apps often open an `.html` attachment in a preview that runs no scripts; the iPhone's file preview is one. For that case the page carries a stand-in inside `<noscript>`: the same line, cut into pieces that CSS places from the properties above, plus a style block in the `<head>` that only applies when scripts are off.

- Where the browser has scroll-driven animations, each piece is uncovered down to 78% of the window as the page scrolls and the text is inked with it, as in the scripted version.
- Elsewhere the page opens with the name and portrait inked on a timer and shows everything else finished, line included.

The stand-in has no tip marker and its line is a little calmer than the scripted one.

## Content still to be replaced

- The service list, the three courses, the three projects, the e-mail address and the Instagram and LinkedIn links are samples.
- The résumé lines in the black section were read from a slide visible in one of the supplied photographs. Some of them were cut off by the frame, so each line needs confirming.
