<p align="center"><img src="brand/logo/respawn-logo-1200.png" alt="Respawn" width="420"></p>

<p align="center"><b>Break the loop.</b> A one-day reset for the life you actually want, plus a two-minute daily loop that keeps it going.</p>

---

## What it is

Respawn turns Dan Koe's "reset your life in one day" protocol into an app you use for one full day, then for two minutes every day after.

| Step | What you do |
|---|---|
| **Prep** | A five-item checklist the night before. |
| **Morning** | 14 questions, one per screen: the pain you tolerate, your anti-vision, a first draft of your vision. |
| **Day** | Six timed interrupt questions (exported as calendar reminders) and three questions for walks. |
| **Evening** | Reread the morning, name the enemy, compress it into one-sentence anti-vision and vision, set the 1-year, 1-month and daily lenses. |
| **Game sheet** | Your one-page plan: anti-vision, vision, mission (1 year), boss fight (1 month), quests (daily levers), rules (constraints). Prefilled from the evening. |
| **Loop** | Tick today's quests, keep a streak, write weekly and monthly reviews. |

## How to use it (MVP)

The MVP runs as a private page on claude.ai. Open it on your phone or Mac. Your answers save automatically to a private store only you can read, with a copy on the device as a fallback.

Each section is stored as its own document and every edit saves only the field that changed, so the phone and the Mac can be open at the same time without overwriting each other. Changes from the other device appear live. If sync fails, a banner says so and your changes stay on the device until you reload.

- **Reminders:** on the Day step, pick the date and tap "Add reminders to calendar". You get an `.ics` file with the six interrupts, each with an alert and its question.
- **Export:** "Copy everything" or "Download as Markdown" on the Home screen.

## Project structure

```
app/
  index.html        The whole app: one self-contained HTML file, no build step
  thumb.png         Preview image
brand/
  README.md         Brand book: idea, voice, logo rules, colour, type, icons
  tokens.json       Design tokens (colours light/dark, type, spacing, radius)
  logo/             Mark and wordmark, SVG + PNG (colour, white, mono, stacked)
  app-icon/         App icon (night and spawn), PNGs 1024 to 16, favicon
  icons/            14 UI icons, 24px line icons, currentColor
  banners/          Open Graph, Instagram post and story, X header (SVG + PNG)
scripts/
  build_brand.py    Generates every brand asset from code
```

## Regenerating the brand

All logos, icons and banners come from `scripts/build_brand.py`. Text is converted to outlines so the SVGs look the same everywhere.

```bash
brew install librsvg fontconfig        # rsvg-convert and fc-match
pip install fonttools
# install Archivo Black and Inter from Google Fonts, then:
python3 scripts/build_brand.py
```

If the fonts aren't found automatically, point to them:
`RESPAWN_DISPLAY_FONT=/path/ArchivoBlack-Regular.ttf RESPAWN_BODY_FONT=/path/Inter-Medium.otf python3 scripts/build_brand.py`

Change colours or banner copy at the top of the script and rerun it.

## Brand at a glance

- **Idea:** an open ring (the loop you're stuck in) with a dot breaking out through the gap (you, respawning).
- **Colour:** paper, ink and one orange, `spawn` `#FF4D1F`, used for one key thing per screen.
- **Type:** Archivo Black for display, Inter for everything else.

## Roadmap

- [x] MVP: single-user page, English
- [ ] Use it on a real Reset Day and collect what's missing
- [ ] Real web app (Next.js + Supabase) with push reminders
- [ ] Portuguese
- [ ] Accounts, if other people will use it
