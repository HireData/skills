Hi! The video is done: 20 seconds, 4:5 portrait (1080×1350, which takes up the most space in the LinkedIn feed). It has no sound and all the text is on screen, because LinkedIn starts videos muted.

**The idea in one line:** new applicants come in, each one answers 3 questions on WhatsApp, and the recruiter's call list ends up with only the people who qualify.

## Storyboard

Storyboard image: `./out/storyboard.png`

| # | Time | On screen |
|---|------|-----------|
| 1 | 0–3.5 s | **"New applicants came in overnight. Who do you call first?"** Six applicant cards appear one by one (Noor, Daan, Lisa, Sam, Eva, Omar, with "Applied 22:14" and so on). |
| 2 | 3.5–5.5 s | **"Every applicant gets 3 quick questions on WhatsApp."** A phone slides in showing a WhatsApp chat from "Your agency": *"Hi Noor! Thanks for applying for Warehouse Operator. 3 quick questions?"* → "Sure!" |
| 3 | 5.5–10 s | Questions 1, 2 and 3 come in one at a time (forklift licence, start within 2 weeks, early shifts), each answered "Yes". The step pills above the phone go faded → active → green tick, so viewers always know where they are. |
| 4 | 10–12 s | *"Great, you're a match! A recruiter will call you soon."* All 3 steps are ticked. |
| 5 | 12–14 s | **"The recruiter only calls the ones who qualify."** The six cards come back and sort themselves into two columns. |
| 6 | 14–16.5 s | **Call these:** Noor, Sam, Eva (3/3 ✓, green call button). **Not a match:** Daan (no forklift licence), Lisa (starts in 3 months), Omar (no early shifts), faded back. |
| 7 | 16.5–20 s | End card: **"3 questions on WhatsApp. You only call the ones who qualify."** + HireData + "WhatsApp pre-screening agent". |

I paced it slowly on purpose: about one chat message per second and a short pause on each key frame, so people can follow it on the first watch.

## Post text (ready to paste)

```
Monday morning. A pile of new applicants came in over the weekend. Who do you call first?

Our WhatsApp pre-screening agent asks every new applicant 3 quick questions, right after they apply. Forklift licence? Start date? Early shifts?

The ones who qualify land on your call list. The rest get an answer too, without you spending your morning on the phone.

Your recruiters only call the people worth calling.

🎥 20 seconds, see it in action 👇

#recruitment #staffing #WhatsApp #recruitmentautomation
```

## Things to check before posting

1. **Is "every applicant" accurate?** The video and the post say every new applicant gets the questions. If the agent only runs for jobs or sources an agency sets up, I'd change it to "new applicants" (a one-word change in scene 2 and in the post).
2. **"The rest get an answer too" (post only).** I wrote this assuming non-matches get a kind follow-up message. If the agent doesn't do that by default, delete that line.
3. **Brand:** I didn't have the HireData logo file or the exact brand colours here, so the end card uses "HireData" as bold text and a neutral navy + green palette. If you send me the logo (SVG/PNG) and brand colours, swapping them in is quick and only re-renders the last scene.
4. **Example questions:** forklift licence / start date / early shifts are made-up examples for a warehouse job. The HireData MCP wasn't connected, so I couldn't pull real ones. With it I would have run `searchAutomations` (to find the live pre-screening agent), `searchMessageTemplates` (for the real WhatsApp question wording) and, only if you want a number in the post, `queryStatistics` (e.g. response rate). I don't have results from any of these, so the video doesn't make any numeric claims.
5. **Want a link or CTA on the end card** (e.g. hiredata.com or "Book a demo")? I left it off to keep it clean, but I can add it.

Possible extras if you want them: a 1:1 square version, a Dutch version, or soft background music.

## Files

- **Video (post this):** `./out/hiredata-whatsapp-prescreening-4x5.mp4` (20 s, 1080×1350, 30 fps, H.264, no audio)
- **Cover image / thumbnail for LinkedIn:** `./out/cover-4x5.png`
- **Storyboard:** `./out/storyboard.png`
- Source animation (HTML, edit text/timings here): `./src/video.html`
- Render script (`node src/render.js video`, then the ffmpeg concat step): `./src/render.js`
- Per-scene clips used for the final cut: `./build/01-overnight.mp4`, `02-whatsapp.mp4`, `03-sort.mp4`, `04-end.mp4` (+ `concat.txt`)

The video isn't in the team Library yet. Once you're happy with it, I'll register it there.
