# Masoud Saeedi landing page

A one-page personal site for a brand consultant and marketing strategist, in Farsi with English set beside it.

The page is one sheet of paper with one hand-drawn ink line on it. The line starts at the tip of the tie in the portrait, is drawn as the reader scrolls, and ends in the circle of the M/S seal. Whatever the line has reached is inked: thin grey words turn heavy and black, grey photographs take colour.

## Files

- `index.html` holds the markup, styles and script. There is no build step.
- `assets/img/` holds the portrait drawings, watercolours and photographs, already cut out and sized for the page.
- `assets/fonts/` holds Estedad and Bodoni Moda with their SIL Open Font License texts. Nothing is loaded from another server.

## Run it

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## How the line is routed

Every empty `<i class="wp" data-wp>` in the markup is a waypoint. The script joins the waypoints from top to bottom, so the route is set by where CSS places them: `--tx` is the line's usual position (the centre on wide screens, the right margin on phones) and `.wp-rail` moves it to the side. Add `data-node` to a waypoint to draw a stop on the line. Add `data-ink` to any element that should be inked when the line reaches it.

## Content still to be replaced

- The service list, the three courses, the three projects, the e-mail address and the Instagram and LinkedIn links are samples.
- The résumé lines in the black section were read from a slide visible in one of the supplied photographs. Some of them were cut off by the frame, so each line needs confirming.
