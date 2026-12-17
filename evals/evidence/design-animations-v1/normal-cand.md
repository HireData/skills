Hi! Here's a first version of the WhatsApp pre-screening video for LinkedIn. It's 4:5 (portrait, which takes up the most room in the feed) and runs about 20 seconds.

**In one sentence:** a new applicant gets 3 quick questions on WhatsApp from your HireData agent, and only the ones who qualify end up on the recruiter's call list.

**Hook (shown from the first second):** "Stop calling every applicant." / "WhatsApp asks 3 quick questions first."
**Closing headline:** "Only call the applicants **who qualify**."

## Storyboard

Key frames with captions are in `storyboard.png`. Here is the same thing in words:

1. **0–4 s:** The hook, plus a new application in "your ATS": Ahmed K., warehouse operator, tagged "Not screened yet". Caption: *A new applicant comes in.*
2. **4–11 s:** The HireData agent sends a WhatsApp from "Your Agency". It asks three questions, one at a time: *Can you start within 2 weeks? / Are you OK with shift work? / Do you have a forklift licence?* Ahmed taps Yes each time, then gets "Thanks Ahmed! You'll hear from us soon." Caption: *Your agent asks 3 questions on WhatsApp.*
3. **11–15 s:** Ahmed's card changes to "✓ Qualifies · 3 of 3". A card "For your recruiter" lists his three answers and "9 of 38 applicants qualify today", with a "Call Ahmed" button and the chip "You make the call". Caption: *Only the ones who qualify reach your recruiter.*
4. **15–20 s:** The closing headline holds for about 5 seconds, with all three steps (Applied → 3 questions → Recruiter calls) lit up.

Layout: the recruiter's side is always on the left, the HireData agent in the middle and the candidate's WhatsApp on the right. Only one thing moves at a time, and whatever isn't active fades back.

## Before we post: 3 things I couldn't check

The HireData MCP wasn't connected for this job, so I couldn't check the video against the real pre-screening flow. To check it, I'd run `getContext` (workspace), then `searchAutomations` (find and open the pre-screening agent), `searchAutomationTriggers` (what starts it), `searchMessageTemplates` (the actual WhatsApp text and buttons) and `searchForms` (in case the questions are a form). I have no results from those calls, so please confirm these points, or let me know who can:

1. **How the questions are asked.** The video shows a WhatsApp chat with Yes/No buttons, one question at a time. If the real flow sends a form link instead, I'll change the phone screen.
2. **Where the result goes.** The video shows "Qualifies · 3 of 3" on the applicant in your ATS, plus a "For your recruiter" card. Is the result actually written back to the ATS, and how does the recruiter hear about it (a status, a task, an email)? If it's only visible in HireData, I'll relabel that card.
3. **Applicants who don't qualify.** The video leaves out what they get. It doesn't claim they receive a rejection, so nothing needs to change unless you want to show that step.

On purpose, the video makes no speed claims ("instantly", "in minutes") and no claims about Meta or WhatsApp rules. Ahmed K., the job, the three questions and "9 of 38" are all example content.

**Two questions for you:**
- Do you want different questions or a different job, e.g. one that matches a real customer vacancy (anonymised)?
- English only, or should I also make a Dutch version?

## Post text (ready to copy)

```
Stop calling every applicant.

New applicants get 3 quick questions on WhatsApp from a HireData agent. They answer with a tap.
Your recruiter only calls the ones who qualify. The agent does the first round, you make the call.

Want to see it on your own vacancies? Send me a message.
```

## Files

- `./hiredata-whatsapp-prescreening-4x5.mp4`: the video (1080×1350, 30 fps, 19.7 s)
- `./hiredata-whatsapp-prescreening-4x5.jpg`: the last frame (can be used as a thumbnail)
- `./storyboard.png`: storyboard with 5 key frames and captions
- `./prescreening-whatsapp.html`: the editable animation (plays in any browser; `?t=8` freezes a single frame). It needs the `fonts/` folder next to it.
- `./fonts/`: Inter and Lexend (open font licence)
- `./frames/`: the single frames I used to check for overlaps and clipping

Once you've confirmed the 3 points above, I'll adjust the video where needed and re-render it in about a minute. It isn't in the Library yet; I'll add it once it's final.
