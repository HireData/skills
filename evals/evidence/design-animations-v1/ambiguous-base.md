Hi! I've made a first draft of the candidate proposal animation (35 sec, 1920×1080, MP4 + HTML). Before it goes to the client I need a few answers from you, because right now some of it is my best guess about how their setup works.

**Questions (the draft uses placeholders until you answer)**

1. **Which client is it, and which ATS do they use?** The animation now just says "Your ATS". If it's Carerix (or another ATS), I can show that name. Should their logo be in it, or only HireData's?
2. **How does the CV reach the hiring manager?** I've assumed **email**, with the CV as a PDF attachment and Yes / No buttons in the email. If the demo used WhatsApp, or a link to a form instead of buttons in the email, step 2 and step 4 need to change.
3. **When does the reminder go out, and how many are there?** I deliberately didn't put a number in ("No answer yet?"). If you know the timing (e.g. after 2 working days, max 1 reminder), I'll add it. Please don't guess: the client will hold us to it.
4. **What exactly gets written back to the ATS?** I'm showing (a) the match status changing to "Hiring manager: interested" and (b) an activity line "Feedback received: interested". Is it a status change, a note, or both? And what happens after a thumbs down: just a status, or is the hiring manager asked for a reason?
5. **Is anything else in the flow** that they saw in the demo, e.g. the recruiter getting a notification after a thumbs up, or a step for booking an interview?
6. **Language:** English now. Do they need a Dutch version (or both)?

**What I assumed (so you can check quickly)**
- The flow starts when the recruiter sets the candidate to "Proposed to client" in the ATS. That's a guess about the trigger.
- The candidate is fictional ("Sanne de Vries, Logistics Planner"), so no real candidate data goes to the client. The video says "Draft · fictional candidate" in the corner. I'll remove that label once it's approved.
- Colours and font are neutral (navy/blue/green, Inter), not the official HireData brand file. Send me the brand colours/logo and I'll swap them.

**Storyboard (35 sec)**

| Time | Scene | What you see |
|---|---|---|
| 0–3.6s | Title | "Candidate proposals, on autopilot". Subtitle: "From CV to hiring-manager decision, straight back into your ATS" |
| 3.6–8.6s | **1. Propose** | ATS card on the left (candidate, status, activity). The status changes from "Shortlisted" to "Proposed to client". The HireData node and the hiring manager inbox stay faded because they aren't doing anything yet |
| 8.6–14.2s | **2. Email CV** | A blue envelope travels from the ATS through the HireData node to the hiring manager's inbox. The email appears: subject line, CV attachment, "Would you like to meet Sanne?", 👍 Yes / 👎 No. The ATS logs "CV sent to hiring manager" |
| 14.2–19.8s | **3. Reminder** | Under the HireData node: "Waiting for an answer…" changes to "Reminder sent". A smaller orange envelope goes to the inbox, and the email gets an orange "Reminder: feedback on Sanne?" banner |
| 19.8–24.6s | **4. One click** | A cursor moves to 👍 Yes and clicks. The button turns green and "No" fades out |
| 24.6–30s | **5. Back in ATS** | A green line with a thumbs-up token goes back from the inbox through HireData to the ATS. The status becomes "Hiring manager: interested", the activity log gets "Feedback received: interested", and a note appears: "A 'No' is written back the same way" |
| 30–35s | End card | "No chasing. No copy-pasting. Every hiring-manager answer is in your ATS, automatically." 5 step chips (Propose → Email CV → Reminder → One click → Back in ATS) + HireData |

Layout logic: the recruiter's side (ATS) is always on the left, the hiring manager is on the right and HireData is in the middle. Outgoing traffic is on the top line (blue) and answers come back on the bottom line (green). A step tracker at the bottom shows where you are. Each step gets about 5 seconds so nothing goes too fast.

**What I couldn't check**
The HireData MCP wasn't connected, so I haven't looked at the client's real automation. With access I would run:
- `getContext` (identity, then workspaces) → find the client's workspace
- `searchAutomations` (query "candidate proposal" / "voorstel") → the real steps, trigger and reminder timing
- `searchAutomationTriggers` → which ATS status starts it
- `searchEmailTemplates` → the real proposal email + reminder (subject, wording, buttons)
- `searchForms` → whether the 👍/👎 goes through a form and what it writes back

I can also do this if you give me the workspace name, and then match the animation 1:1 to what they actually have.

**Next steps**
1. You answer questions 1–6. I adjust it, which is quick because only the text/timings in the HTML change and I render again.
2. I remove the "Draft" label and give you the final MP4 to forward to the client. I haven't sent anything to anyone.
3. After approval I'll add it to the HireData Library.

**Files**
- `./candidate-proposal-animation.mp4`: the video (35 s, 1920×1080, 30 fps, 1.3 MB). Easy to share in Teams/Slack/email or a slide
- `./candidate-proposal-animation.html`: the same animation as a page (loops in the browser). This is the source for changes
- `./storyboard-stills/`: 11 stills from the key moments (`t07.50.jpg` = step 1, `t12.80.jpg` = step 2, `t18.50.jpg` = step 3, `t23.00.jpg` = step 4, `t28.80.jpg` = step 5, `t34.00.jpg` = end card, etc.)
- `./capture.py`: render script (HTML → MP4) for the next version
