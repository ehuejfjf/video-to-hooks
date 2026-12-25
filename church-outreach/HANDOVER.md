# Handover: church website outreach

Last updated 25 December 2026. Branch: `claude/video-review-4rscd0`.

## What this project is

Hwee Heng (young believer and photographer, mentored by Marc Teo) is offering churches a free or low-cost website redesign in return for a testimonial. This folder holds the concept sites, the scripts that build them, and the photos and clips they use.

## Rules to keep following

- Use each church's own brand: real photos, logo and colours. Keep designs simple.
- True facts only. Never invent facts. Anything missing shows a yellow `[NEEDED: ...]` tag on the site.
- Never change a church's real mission or vision. Quote it exactly.
  - FCBC: "To Preach the Gospel / To Build the Church / To Serve the Nations / To Bless Society"
  - HTC: "To be a caring community of believers in Jesus Christ, our Lord and Saviour. We seek to fulfil the Great Commission in the power of the Holy Spirit."
- No long dashes in anything Hwee Heng will use.
- Skip Chinese-language churches.
- Keep private details out: no member names, no personal emails or phone numbers.
- Phone-safe pages: JPG photos, no lazy-loading, no links that open a new tab.
- No giving page for a church that doesn't take online giving.
- Git: work and push only on `claude/video-review-4rscd0`. No pull requests unless asked.

## The two main sites

Previews open through raw.githack.com. The first visit shows a "One more step" page: tap **Open the page**.

| Site | Builder | Output | Latest live link |
| --- | --- | --- | --- |
| FCBC, Dan Martell-style layout | `build_fcbc_dm.py` (uses `build_fcbc_site.py`) | `mockups/fcbc-dm/` | https://raw.githack.com/ehuejfjf/video-to-hooks/9119536/church-outreach/mockups/fcbc-dm/index.html |
| Holy Trinity Church (HTC), same layout | `build_htc_dm.py` (standalone) | `mockups/htc-dm/` | https://raw.githack.com/ehuejfjf/video-to-hooks/1cb74db/church-outreach/mockups/htc-dm/index.html |

**Desktop view on a phone:** `mockups/desktop-view.html` shows any site at 1440px wide, shrunk to fit the screen. Add `?site=htc-dm` for HTC.

**Known issue:** the desktop view's page dropdown only lists FCBC's page names, so some won't open for HTC.

Rebuild with `python3 build_fcbc_dm.py` or `python3 build_htc_dm.py`.

**Last checks**

| Site | Live checks | Accessibility audit | Sideways scrolling, 320 to 1440px |
| --- | --- | --- | --- |
| FCBC | 33 passed, 0 problems | clean | none |
| HTC | 30 passed, 0 problems | clean | none |

### What both sites share

- The big group photo first. For FCBC that's the 40th anniversary photo; for HTC, the young adults photo.
- A headline with one coloured phrase, and a row of real numbers.
- Photo cards grouped by who they're for.
- Warm sand background instead of white.
- A sticky "Plan your visit" bar along the bottom.
- An internal page behind every link.
- Short, silent video loops:
  - Mixkit stock footage, free licence, stored in `sources/fcbc-clips/`
  - **placeholders, not church footage**
  - they pause off screen and for users who turn on reduced motion
  - FCBC's opening clip has a pause button

### FCBC pages

index, visit, watch, next-steps, cell-groups, encounter, baptism, ministries, about, give, contact, 404.

- Hwee Heng's own Instagram crops are in `sources/fcbc/ig-*.jpg`: the baptism declaration, the boy being baptised, and the 40th anniversary family photo.
- **Still needed:**
  - a newcomer's story
  - a photo of the senior pastors
  - the 2027 baptism dates
  - the next Encounter Weekend dates

### HTC pages

index, visit, watch, cell-groups, children, youth, events (Christmas), about, chinese (华文堂), contact, 404. There's no give page.

- Facts come from holytrinitychurch.org.sg and the English bulletin of 20 December 2026.
- **Still needed:**
  - how long a service takes
  - the dress code, and whether someone welcomes guests at the door
  - cell groups by age, and where each meets
  - Sunday School ages, and how children are checked in
  - when NET Youth meets each week
  - links to the latest sermon videos
  - staff photos and a short church history
- HTC has no official motto. The headline "A spiritual home for life's journey" is our wording, taken from the vicar's welcome message.

## Other sites in `mockups/`

Earlier versions and other churches: `fcbc/` (v2), `fcbc-apple/`, `holy-trinity-church-full/`, `chapel-of-the-resurrection-full/`, `elim-church-full/`, plus single-page mockups for other churches.

## Pending requests

1. **Social media buttons** (`design-notes.md`): add each platform's logo to the Instagram, Facebook, YouTube and WhatsApp buttons on every site. Noted but **not applied yet**. Hwee Heng said to wait.
2. **Offered but not answered:**
   - turn FCBC's remaining outside links (mission trips, GKidz volunteering, giving) into internal pages
   - fix the desktop view's page dropdown for HTC
   - update the progress artifact

## FCBC outreach message

Background: Hwee Heng has attended FCBC since August 2025 and went to Encounter Weekend in May 2026. On 15 August 2026 he emailed FCBC HR to offer photography and to apply for the videographer role. There was no reply.

Marc's feedback on 24 December: "overall message is ok", make it "slightly shorter". This is the shortened version:

```
Hi [name]! Hope you had a blessed Christmas 😊

I'm Hwee Heng, and I've been part of FCBC since August 2025. It's really become my church home, especially after Encounter Weekend in May. I also wrote in to the media team in August, as photography is something I love and hope to use to serve the church.

Over the past few weeks, I've been working on a concept redesign of our church website, using our own photos, the FCBC red, and our mission. I've attached some screenshots below!

I imagined a friend I'd invite to church checking our website before coming down. When I tried it on my phone, I saw a banner for October events, and had to tap around to find the service times. Totally a small thing, but I thought it'd be nice if new friends could find everything easily, like service times, GKidz and what to do after their first visit.

I also wanted it to feel like FCBC, opening with our 40th anniversary family photo and real moments like baptisms. I hope that when someone opens it, it feels like walking into God's house, and they feel welcomed home to know Him.

Would love to hear what you think! If it's ever helpful, I'd be really happy to help with the website for free 🙏🏻 No pressure at all, totally okay if it's not something the church is looking at now.

Have a blessed New Year!
Hwee Heng
[phone number]
```

**How it will be sent**
- **Screenshots, not a link.** Attach about 4:
  - the homepage top
  - the "place for you" cards
  - the story with the mission
  - the phone view of Get connected

  Crop out the "Concept redesign" bar and any yellow tags. Leave out the stock video clips, or call them placeholders.
- **Who to send it to:** someone Hwee Heng knows, such as a cell leader or a Young Adults contact who looks after the website. Fall back to connectwithus@fcbc.org.sg.

**Before sending:** check on a phone that the "October events" banner is still on fcbc.org.sg. The site blocks visitors from outside Singapore, so it was checked through www.app.fcbc.org.sg.

**Things Hwee Heng corrected along the way:**
- The website isn't the first place people look; it's where they decide whether to come. Don't call it a "funnel".
- FCBC's current site doesn't use stock images, so don't compare against that.
- Leave Reserved for Friends out unless Hwee Heng confirms he went.

## Earlier outreach template (for other churches)

Use "Church A" as the placeholder for the church's name. Marc's advice:
- Keep the ask small: a free review plus a mockup.
- Mention a friend in the church if there is one.
- End with "if not, no problem at all".
- Marc reviews drafts before they're sent.
- Target: 5 to 10 replies within a month.

## Test tools

These live in the session scratchpad, which may be cleared. They're easy to recreate.

- `audit.js`: axe accessibility audit, tap-target sizes and H1 count for each page.
- `verify_site.js`: live end-to-end test. It checks:
  - images load
  - internal links and anchors work
  - no links open a new tab
  - the phone menu opens and closes
  - tapping Instagram opens it
  - the map loads
  - no script errors

  Run it with: `node verify_site.js <base-url> <pages> '<title regex>'`.

The first live run after a push can time out; running it again fixes it.
