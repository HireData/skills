# Formats and styles

| Format | Size (stage → video) | Where | How |
|---|---|---|---|
| 1:1 | 720×720 → 1080×1080 | Website use-case pages, newsletter | `assets/template.html`, any scene |
| 4:5 | 720×900 → 1080×1350 | LinkedIn feed (takes the most room on a phone) | `format: '4:5'` and `hook: [line1, line2]` in the scene, or `assets/announce-4x5.html` |
| 16:9 | 1920×1080 | Decks, demos, partner and client material sent after a meeting | Build a page at that size with the same rules; expose `window.SIZE`, `setT(t)`, `SCENE.dur` and `READY` so `scripts/render.js` can render it; render with `OUT_W=1920` |

## 4:5 for LinkedIn

- The hook band sits on top from the first frame, because most viewers decide in the first second. Make it personal or surprising ("I'm not a developer.") rather than a product name.
- Stack the story vertically: request on top, the HireData mark in the middle, the result below. A side-by-side square layout squeezed into 4:5 leaves the content small.
- Write the post text with it: a first line that works without the video, two or three short lines on what happens, one clear call to action (for a beta: "Want to try it? Send me a message").

## HireData style

Background `#F7F7F2`; ink `#0F132F`; muted `#5A6378`; teal `#7DC2CA`; deep teal `#0A93A3` (text `#00747E`); WhatsApp bubble green `#DCF3C9`; warnings in amber. Lexend for headlines and big numbers, Inter for everything else. The HireData mark (`assets/hd-icon.svg`) with a pulse ring and dashed teal wires stands for the agents; the logo (`assets/hd-logo.svg`) closes announcement videos.

## Partner style

Material that goes out under a partner's name (an ATS or another software partner showing a joint flow to their client) uses the partner's colours, fonts and logo, with "Automation by HireData" on the end screen.

- Take the colours and fonts from the partner's own material (their one-pager or website) and use the logo file they supply. Do not redraw a logo.
- Show the partner's own product strength explicitly when it is part of the flow (for example a CV builder that produces the CV in the client's look and feel).
- Keep HireData visible in the loop: the step where HireData's agents act is labelled as such.
- The partner approves the video before it is sent anywhere. Client names and client branding inside it need the client's consent too.
