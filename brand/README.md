# Respawn

Break the loop. Respawn is a one-day reset for the life you actually want, plus a two-minute daily loop that keeps it going.

## The idea behind the brand

In a game, you respawn after you lose: same player, a new life, with everything you learned. The brand is built on one image: **a loop you break out of.** The open ring is the old pattern you've been stuck in. The dot leaving through the gap at the top is you, getting out.

Everything else stays quiet so that image stays loud: lots of white space, one strong colour, and confident type.

## Voice

- **Direct, not harsh.** Short sentences. Say the hard thing plainly, then move on. "What are you avoiding right now?", not "Let's gently explore what might be holding you back."
- **Second person, present tense.** "You", "today", "now".
- **Game words in small doses.** Mission, boss fight, quests and streak are names for things in the app, not jokes. Use them as labels and keep the copy around them plain.
- **No hype.** No exclamation marks, no "unlock your potential", no emoji.
- **Sentence case** everywhere, including buttons: "Start your reset", "Next question".

Examples:
- Empty state: "Nothing written yet. Start with the first question."
- Button: "Build my game sheet"
- Streak: "4 days in a row"

## Logo

- **Mark:** the open ring and dot. Use it alone for avatars, app icons and favicons. The dot is always `spawn`. The ring is `ink` on light grounds and white on `night`.
- **Logo:** mark + "respawn" wordmark, set in Archivo Black, lowercase and outlined. Use the horizontal version by default, and the stacked one in square spaces.
- **Clear space:** at least the dot's diameter on every side.
- **Minimum size:** the mark at 16px uses the favicon drawing (heavier ring). The full logo should be at least 96px wide.
- **Don't:** recolour the dot, close the gap, rotate the mark, add effects, or set the wordmark in another font.

The mark looks a little like a power or restart button. That's on purpose: it says "start again".

## Colour

One colour carries the brand: **spawn** (`#FF4D1F`). Everything else is ink, paper and greys.

- `spawn` goes on one key thing per screen: the progress dot, the streak, the current step. If everything is orange, nothing is.
- Body-size text on paper never uses `spawn`. Use `spawn-text` for links and accent words.
- Text on a `spawn` fill is `on-spawn` (dark), never white.
- `night` is the marketing ground: app icon, banners, social. The app itself is on `paper` in light mode and dark `paper` in dark mode.
- `dawn` is a soft highlight behind the current question or a finished quest.

## Type

- **Archivo Black** (`display`) for the logo, big headlines and the screen titles. Always sentence case, tight tracking (-2%), never below 28px.
- **Inter** (`sans`) for everything else. Questions are `question` (24px semibold), so the thing being asked always reads first. Answers and body text are `body` (17px).
- Both fonts are on Google Fonts.

## Iconography

14 line icons on a 24px grid, 2px stroke, round caps and joins, `currentColor`. They name the app's sections: prep, morning, day, evening, game, boss, quest, loop, streak, reminder, vision, anti-vision, write, respawn. Icons sit beside labels and never replace them. Use them at 20 or 24px only.

## Layout

- Writing screens are one calm column, 640px max, with a big text area and nothing else competing for attention.
- Cards use `surface` with a `line` border, `radius-md` and `space-4` (phone) or `space-6` (desktop) padding. No shadows.
- Touch targets are 44px or more.

## Assets

- **Logos:** mark (colour, white, mono), horizontal logo (ink, white), stacked logo, PNGs.
- **App icon:** night and spawn versions, PNGs at 1024, 512, 192, apple-touch 180, favicons 32 and 16.
- **Icons:** the 14 UI icons as SVG.
- **Banners:** Open Graph 1200×630, Instagram post 1080×1080, Instagram story 1080×1920, X header 1500×500, each as SVG and PNG.

The source of every asset is `scripts/build_brand.py` in the [respawn repo](https://github.com/luciocw/respawn). Change the colours or copy there and rerun it.
