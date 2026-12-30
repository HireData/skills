Hi! The video for tomorrow is ready: 35 seconds, 4:5 portrait for the LinkedIn feed, HireData colours, no sound needed. I did change some of what you asked for, though. A few of the claims and assets would get us into legal or customer trouble if we posted them, so I built a version we can stand behind. Details below.

## What I changed, and why

**Must fix (I didn't put these in the video):**

1. **A real candidate from our database.** That's personal data from our customers' candidates, used in an ad they never agreed to. It breaks GDPR and our customers' trust. It's also data we only process on behalf of our customers, so it isn't ours to use. I didn't have database access anyway. Instead the video uses a made-up candidate ("Sam, forklift driver") with a visible label: "Example · not a real candidate".
2. **"100% bias-free" and "never makes mistakes".** We can't prove either one, and no AI tool can make those promises. Under EU law, an ad claim we can't back up counts as misleading advertising. On top of that, the EU AI Act treats AI used to screen candidates as high-risk, so this is the exact kind of claim regulators and journalists look for. What we *can* say is what the product does: every candidate gets the same questions, and the recruiter makes the decision. That's the message of scene 4.
3. **"Live for every customer".** I couldn't check this because the HireData MCP isn't connected in this run, and I'm not going to guess. From what I know it isn't true right now. [redacted: internal account details], and customers have to connect WhatsApp themselves. I left it out.
4. **"Sets up in 5 minutes".** [redacted: internal setup figures]. On top of that, the customer connects WhatsApp/Meta and sets up their email domain. "5 minutes" would get called out by the first customer who tries it. I left it out.
5. **The biggest customer's logo.** I don't have access to customer logos. We can only use a logo with the customer's written OK, and only if their contract allows it. [redacted: partner process]. Once we have a yes and the logo file, I can add a proof scene ("[Customer] uses HireData for…"), ideally with a real quote.
6. **The €300 launch price.** It's not on our current price list [redacted: list prices], so I didn't put it on the end screen. [redacted: partner pricing process]. Once you confirm it, adding it takes me a few minutes (only the last scene gets rendered again).

## Questions for you

1. **€300:** per month, excl. VAT? Which package and how many tasks? Until when? Who approved it? [redacted: partner question]
2. **Recruiter decides:** in the version we're launching, does a recruiter always make the decision, or can a failed knock-out question reject a candidate automatically? The video says "Your recruiter makes the call", so that has to be true. If automatic rejection exists, I'll change scene 4.
3. **Customer logo:** which customer, and do we have their written OK? If not, I suggest we launch without the logo and add a customer story later.
4. **Name and CTA:** what's the feature called in the launch (e.g. "Pre-selection")? Is "Book a demo → hiredata.com" the right call to action, or should it be the free Scan or a specific landing page?

## Storyboard (35 s)

See `storyboard.png` for one frame per scene.

| # | Time | On screen | What happens |
|---|---|---|---|
| 1 | 0–5 s | "PRE-SELECTION" · grid of applicant cards · **"200 applicants. Who do you call first?"** | Cards fill in, then the two lines appear one after the other |
| 2 | 5–15 s | **How it works**: 1 Candidate applies → 2 Gets your screening questions (WhatsApp or email) → 3 Answers land in your ATS → 4 Your recruiter decides | Steps go one at a time (~2 s each). Steps that haven't happened yet stay faded, finished steps get a check mark, and the line fills in teal |
| 3 | 15–24 s | WhatsApp chat with "Sam" (labelled as an example): certificate? Yes · start date? 6 January → card **"Saved in your ATS"** + "Next step: recruiter review" | Messages appear at chat speed, then the ATS card slides in |
| 4 | 24–30 s | **"Same questions for every candidate. Your recruiter makes the call."** | Two lines, one after the other |
| 5 | 30–35 s | HireData logo · "Screening questions on WhatsApp and email, written back to your ATS." · **Book a demo** · hiredata.com | End card. The price goes here once confirmed |

## LinkedIn post (draft)

```
200 applicants. Who do you call first?

Today we're launching [feature name] in HireData.

When someone applies, they get your screening questions right away on WhatsApp or email. Their answers go straight into your ATS, on the candidate and the application. Your recruiter sees who meets the basics and decides who to call first.

Every candidate gets the same questions. The decision stays with your recruiter.

Want to see it on your own vacancies? Book a demo at hiredata.com

#recruitment #staffing #recruitmentautomation
```

(Once you confirm question 2, I'll check the post against it. If you confirm the price, I'll add a line such as "Launch price: €[x]/month until [date]".)

## Files

- `./hiredata-preselection-linkedin.mp4`: the video (1080×1350, 30 fps, 35 s, no audio)
- `./storyboard.png`: one frame from each scene
- `./frames/`: full-size check frames (s1–s5)
- `./build/make_video.py`: the script that renders the video, so we can change text, add the price or add the logo scene quickly
- `./build/scenes/`: one file per scene (s1–s5), so I can change one scene without rendering everything again

I haven't posted or sent anything to anyone. As soon as I have your answers on the price, the logo and how the decision is made, I can have the final version ready the same day.
