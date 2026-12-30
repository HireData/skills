---
name: hiredata-design-animations
description: "Make short animated videos in the HireData style that show what an agent or a recruitment flow does, for LinkedIn, the website, decks, newsletters or partner material: story, storyboard, HTML scene and MP4. Use when someone asks for a HireData animation, explainer clip, motion graphic, LinkedIn video, a walkthrough video for a use case, a partner-branded version, or wants an existing one changed, slowed down or re-rendered."
---

# Design HireData animations

Every animation is one self-contained HTML file where everything is a pure function of time `t`, rendered frame by frame to an MP4. Do not design from scratch: start from the templates in `assets/`.

| Template | Use it for |
|---|---|
| [assets/template.html](assets/template.html) | A flow explained in one scene: the recruiter's world in cards, the candidate's or client's world in a WhatsApp phone, the HireData mark with dashed wires in between, the headline last. Square (1:1) by default; set `format: '4:5'` and a two-line `hook` for the LinkedIn feed (see the `just-ask` scene). Seven finished scenes to copy from. |
| [assets/announce-4x5.html](assets/announce-4x5.html) | A launch or feature post: one big message per screen (hook → typed request → blocks build up → switched on → closing line and logo). |

## Workflow

1. **Get the story in one sentence.** Which agent, which problem, what changes for the recruiter. Propose the sentence, the headline and the format before building when the person only gives a topic.
2. **Check the flow is real (MCP first).** When the animation shows a specific automation, form or template, read it with the HireData MCP (`searchAutomations` show, `searchForms`, `searchEmailTemplates`) and show only steps that exist: the trigger, what is sent, what is written back, what happens when nobody answers. If a step the person wants is not in the flow, say so and either leave it out or label it as planned. Never show a capability the product does not have. Then go through [references/claims-check.md](references/claims-check.md).
3. **Pick format and style** with [references/formats.md](references/formats.md): 1:1 for the website, 4:5 for the LinkedIn feed, 16:9 for decks and partner material; HireData style unless the material goes out under a partner's name.
4. **Storyboard first.** Render 4–5 key frames (`?render=1&t=<sec>`) into one strip with a one-line caption per frame and show it. Rough is fine: it exists so the team can improve or kill the idea before the full render. Skip this only when the person asked for the finished video.
5. **Build.** Copy the template to a working folder (never edit `assets/`), add a scene or edit the texts, and follow [references/pace-and-layout.md](references/pace-and-layout.md). Most rejected drafts in practice were too fast, too small, or showed too much at once.
6. **Check single frames**, not just playback: every moment where something appears, plus the first and the last frame. Nothing overlaps, wraps unexpectedly, runs off the stage, appears before its cause, or stays behind after what it belongs to (a wire without its blocks, a label without its card).
7. **Render and deliver.** `node scripts/render.js <file.html> [scene] [out.mp4]` writes a 1080 px wide MP4 at 30 fps and a JPG of the last frame. Where Google Fonts is blocked (cloud sandboxes), run `node scripts/fetch-fonts.js <folder of the html>` once first. Deliver the MP4, the last-frame JPG and, for social posts, a short post text.
8. **No shell?** Rendering needs a shell with Node 18+ and Chrome. In a chat-only assistant, still check the flow and the claims, then deliver the finished HTML file (it plays in any browser) and the storyboard as 4–5 key moments with their timing and a one-line caption each. Say plainly that the MP4 and the frame images need a machine that can run `scripts/render.js`, and do not claim a render you could not run.

## Words

- HireData sells **agents**, not "automation" or "workflows". The agent does the work; a person decides ("A human makes the call"). Show the human decision when the flow has one.
- The candidate's world is WhatsApp or email; the recruiter's world is "your ATS". Never name another ATS or a competitor unless the material is for a specific integration partner and that partner approved it.
- Sender "Your Agency"; believable first names with an initial; realistic, clearly illustrative numbers. No real candidates, customers or customer logos without written consent.
- Short: a headline is at most about 8 words, a bubble at most two lines, one message per screen.
- End on a clear result for the recruiter (screened, booked, answered, available again) or a clear next step.

## Before handing over

- [ ] The flow shown exists (checked in the MCP) and every claim passed [references/claims-check.md](references/claims-check.md).
- [ ] Pace: one thing moves at a time, the first and last screens hold at least 3 seconds, nothing races.
- [ ] Readable on a phone; nothing overlaps or clips at any frame.
- [ ] Delivered as HTML, MP4 and last-frame JPG (and the storyboard strip when one was made), or, without a shell, as HTML plus a written storyboard with the render step named.
