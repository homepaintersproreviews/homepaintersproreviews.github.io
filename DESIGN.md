---
name: Home Painters Pro Reviews
description: Twenty-four Google reviews taped to a primed wall, with one painted swatch to ask for a quote.
colors:
  primed-wall: "#f2f3ef"
  primed-wall-shade: "#e9eae4"
  charcoal-ink: "#20242a"
  pencil-grey: "#4a5049"
  painters-tape-blue: "#58a8e6"
  tape-sheen: "#7dbcec"
  deep-swatch-green: "#2f5d4a"
  second-coat-green: "#264d3d"
  drop-cloth: "#d8d0bf"
  drop-cloth-ink: "#3a362e"
  note-paper: "#ffffff"
  band-condo-grey: "#cdd6d8"
  band-house-sage: "#ccd5c2"
  band-repeat-clay: "#e2cdbd"
  band-more-cream: "#e4dcc4"
typography:
  display:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "clamp(3rem, 8.4vw, 6rem)"
    fontWeight: 800
    lineHeight: 0.9
    letterSpacing: "-0.01em"
  headline:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "clamp(1.8rem, 3vw, 2.4rem)"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "-0.005em"
  headline-close:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "clamp(2.2rem, 5vw, 3.6rem)"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "-0.005em"
  title:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "1.45rem"
    fontWeight: 800
    lineHeight: 1.1
    letterSpacing: "0.01em"
  body:
    fontFamily: "Barlow, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.65
  body-intro:
    fontFamily: "Barlow, system-ui, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "0.85rem"
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "0.06em"
  button:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "1.05rem"
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "0.06em"
  marker:
    fontFamily: "Permanent Marker, Barlow Condensed, sans-serif"
    fontSize: "1.05rem"
    fontWeight: 400
    lineHeight: 1
rounded:
  none: "0px"
spacing:
  gutter: "clamp(16px, 4vw, 40px)"
  hero-top: "clamp(28px, 6vw, 72px)"
  hero-bottom: "clamp(40px, 7vw, 88px)"
  hero-gap: "clamp(32px, 5vw, 72px)"
  section-gap: "clamp(56px, 8vw, 96px)"
  review-block: "34px"
  band-pad: "48px 32px 40px"
  band-pad-phone: "40px 20px 30px"
  list-indent: "clamp(24px, 4vw, 64px)"
  action-gap: "14px 26px"
  container: "1240px"
components:
  tape-label:
    backgroundColor: "{colors.painters-tape-blue}"
    textColor: "{colors.charcoal-ink}"
    typography: "{typography.marker}"
    rounded: "{rounded.none}"
    padding: "0.55em 1.1em 0.5em"
  tape-holder:
    backgroundColor: "{colors.painters-tape-blue}"
    rounded: "{rounded.none}"
    width: "132px"
    height: "30px"
  tape-pin:
    backgroundColor: "{colors.painters-tape-blue}"
    rounded: "{rounded.none}"
    width: "96px"
    height: "26px"
  button-swatch:
    backgroundColor: "{colors.deep-swatch-green}"
    textColor: "{colors.note-paper}"
    typography: "{typography.button}"
    rounded: "{rounded.none}"
    padding: "0.95em 1.4em"
  button-swatch-hover:
    backgroundColor: "{colors.second-coat-green}"
    textColor: "{colors.note-paper}"
  button-swatch-small:
    backgroundColor: "{colors.deep-swatch-green}"
    textColor: "{colors.note-paper}"
    rounded: "{rounded.none}"
    padding: "0.75em 1em"
  link-call:
    textColor: "{colors.charcoal-ink}"
    typography: "{typography.button}"
  taped-note:
    backgroundColor: "{colors.note-paper}"
    textColor: "{colors.charcoal-ink}"
    rounded: "{rounded.none}"
    padding: "44px clamp(22px, 3vw, 36px) 28px"
  painted-band:
    backgroundColor: "{colors.band-condo-grey}"
    textColor: "{colors.charcoal-ink}"
    rounded: "{rounded.none}"
    padding: "{spacing.band-pad}"
  review:
    textColor: "{colors.charcoal-ink}"
    typography: "{typography.body}"
    padding: "34px 0"
  drop-cloth-footer:
    backgroundColor: "{colors.drop-cloth}"
    textColor: "{colors.drop-cloth-ink}"
    rounded: "{rounded.none}"
  index-mark:
    backgroundColor: "{colors.charcoal-ink}"
    width: "6px"
    height: "18px"
  index-mark-current:
    backgroundColor: "{colors.painters-tape-blue}"
    width: "6px"
    height: "28px"
---

# Design System: Home Painters Pro Reviews

## Overview

**Creative North Star: "Blue Tape on a Primed Wall"**

The page is a freshly primed wall in a room mid-job. Reviews hang on it the way a painter tapes notes up: torn strips of blue painter's tape hold the paper, label the sections and carry the rating. One deep green swatch is painted straight onto the wall, and that swatch is the quote button. At the bottom the wall gives way to a canvas drop cloth, where the closing call and the footer sit. Everything is square-cut and straight; the only angles are the small tilts of taped paper and tape.

Density is a reading page, not a gallery. Reviews run as one column of prose that hangs off a single vertical ink line (the cut line), each group beside its own painted colour band. Type is a working pair: condensed industrial caps for everything you scan (headings, names, buttons, dates) and a plain humanist sans for everything you read. A marker hand appears only on tape, as if written on it. The system rejects the contractor default of white cards with gold stars in a grid: stars are small, ink-coloured and never gold, and reviews are not boxed.

**Key Characteristics:**
- A cool off-white wall with wide, faint roller laps as the ground.
- Painter's-tape blue, with torn ends, is the only label and holder material.
- One painted green swatch is the single primary action.
- Square corners everywhere; tilt comes only from taped paper (about 1 degree) and tape (1.5 to 4 degrees).
- Condensed caps to scan, Barlow to read, Permanent Marker only on tape.
- Canvas drop cloth closes the page.

## Colors

A cool, low-chroma wall-and-ink palette with three material accents: tape blue, swatch green and canvas beige, plus four muted paint-chip bands.

### Primary
- **Deep Swatch Green** (`deep-swatch-green`): the painted quote swatch, in the header, the hero and the drop-cloth close. Also the link hover colour on the wall. It is the only saturated dark fill on the page.
- **Second Coat Green** (`second-coat-green`): the swatch's hover state, rolled on from the left over the first coat.

### Secondary
- **Painter's Tape Blue** (`painters-tape-blue`): every tape strip (rating label, note holders, section pins), the current mark in the review index, the focus ring and text selection.
- **Tape Sheen** (`tape-sheen`): a 1px inset highlight along the top edge of tape.

### Tertiary
- **Drop Cloth** (`drop-cloth`) with **Drop Cloth Ink** (`drop-cloth-ink`): the closing footer band and its text and links.
- **Paint-chip bands**, one per review group, set inline per section as `--band`: **Condo Grey** (`band-condo-grey`, condo and apartment), **House Sage** (`band-house-sage`, house, exterior and basement), **Repeat Clay** (`band-repeat-clay`, repeat clients and referrals), **More Cream** (`band-more-cream`, more reviews).

### Neutral
- **Primed Wall** (`primed-wall`): page ground, the sticky header at 94% opacity, and `theme-color`.
- **Primed Wall Shade** (`primed-wall-shade`): the scrollbar track.
- **Charcoal Ink** (`charcoal-ink`): all headings and body text, the 2px rule above each group, the 1px cut line, star fill, and index marks at 16% opacity. Review dividers use it at 14%, the header rule at 12%.
- **Pencil Grey** (`pencil-grey`): secondary text (intro, review dates, index label, the empty-review line) and the scrollbar thumb.
- **Note Paper** (`note-paper`): the taped review notes, and text on the green swatch.

### Named Rules
**The One Swatch Rule.** Deep Swatch Green fills only the quote action. No other button, band or surface is painted green.

**The Tape Is Blue Rule.** Painter's Tape Blue appears only as tape, as the current index mark, and as the focus and selection colour. It is never a text colour or a background block.

**The No Gold Rule.** Stars are 15px and Charcoal Ink. The rating is carried by words on tape ("5 out of 5 · 24 Google reviews"), not by gold stars.

## Typography

**Display Font:** Barlow Condensed 600/800 (with Arial Narrow, sans-serif)
**Body Font:** Barlow 400/600 (with system-ui, sans-serif)
**Label Font:** Permanent Marker 400 (with Barlow Condensed), on tape only

All five faces are self-hosted WOFF2 (Latin subset) in `fonts/` with `font-display: swap`; Barlow Condensed 800 and Permanent Marker are preloaded.

**Character:** Barlow Condensed caps read like stencilled job-site lettering and keep long headings and names compact; Barlow underneath is a calm, open reading face. The marker is the painter's own hand, and it only ever writes on tape.

### Hierarchy
- **Display** (800, clamp 3rem to 6rem, line-height 0.9, uppercase): the H1 only.
- **Headline** (800, clamp 1.8rem to 2.4rem, line-height 1, uppercase): each group heading in its painted band. The closing "Want your walls on this list?" grows to clamp 2.2rem to 3.6rem.
- **Title** (800, 1.45rem, line-height 1.1, uppercase, +0.01em): reviewer names, which are links to their Google Maps profiles; 1.3rem under 480px. The note heading in the footer uses 800 at 1.5rem.
- **Body** (400, 1.0625rem, line-height 1.65): review text, max 68ch. The hero intro is 1.125rem in Pencil Grey, max 58ch.
- **Label** (600, 0.85rem, +0.06em, uppercase): review dates ("August 2026 · Google review"), the index label (0.8rem). Band links use 600 at 1rem, +0.04em.
- **Button** (600, 1.05rem, +0.06em, uppercase): the swatch; 1.3rem in the hero, 0.9rem in the header. The call link is 600 at 1.15rem, +0.04em.
- **Marker** (400, 1.05rem, line-height 1): text on tape; 1.2rem on the hero rating.

### Named Rules
**The Marker Only On Tape Rule.** Permanent Marker is used for text written on a tape strip and nowhere else.

**The Scan In Caps, Read In Barlow Rule.** Everything a visitor scans (headings, names, dates, buttons, links in bands) is Barlow Condensed uppercase; every sentence a visitor reads is Barlow in sentence case.

## Layout

One centred container, max 1240px, with a fluid gutter (clamp 16px to 40px) on the header, hero, groups and footer.

- **Header:** sticky, translucent wall colour, a 1px ink rule at 12%. Logo (34px tall, 28px under 480px) left, the review index centred, a small swatch right.
- **Hero:** two columns (1.05fr / 0.95fr), gap clamp 32px to 72px. Left: H1, tape rating with stars, intro, actions (swatch, call link, "See the reviews on Google" on its own line). Right: the first review as a taped note.
- **Groups:** each group is a two-column grid: a 22rem painted band on the left, the review list on the right. A 2px Charcoal Ink rule tops each group. The list has a 1px ink left border (the cut line) and an indent of clamp 24px to 64px. Band content is sticky at 64px from the top while its list scrolls.
- **Reviews:** 34px vertical padding, a 14% ink divider between them, max 68ch. Name and stars share a baseline row, wrapping on narrow screens.
- **Footer:** two columns (1.1fr / 0.9fr): the closing heading and actions left, a taped note right, then a full-width footer line under a 30% canvas-ink rule.
- **Scroll:** smooth scrolling, scroll-padding-top 88px so anchored reviews clear the sticky header.

**Responsive:**
- Under 1000px: hero and footer stack to one column; the note tilt drops to 0.6 degrees.
- Under 820px: groups stack (band above list); the band is no longer sticky and pads 40px 20px 30px; the cut line goes away; the index label hides.
- Under 600px: the review index is hidden (visibility, so the header keeps its spacing).
- Under 480px: smaller logo and reviewer names.

## Elevation & Depth

Mostly flat: the wall, bands, cut line and drop cloth sit on one plane. Depth is given only to things physically stuck on the wall: paper notes and tape lift slightly, and the swatch carries a light shadow. Shadows are soft and ambient, tinted with Charcoal Ink, never hard offset.

### Shadow Vocabulary
- **Taped note** (`box-shadow: 0 1px 2px rgba(32,36,42,.08), 0 14px 34px rgba(32,36,42,.12)`): the hero review and the footer note, paper standing slightly off the wall.
- **Tape strip** (`box-shadow: 0 1px 0 #7dbcec inset, 0 2px 4px rgba(32,36,42,.14)`): a sheen on top and a thin contact shadow.
- **Swatch rest** (`box-shadow: 0 2px 6px rgba(32,36,42,.18)`), **swatch hover** (`0 4px 12px rgba(32,36,42,.24)`).
- **Tape mid-press** (`0 10px 18px rgba(32,36,42,.22)`): only the first frame of the press animation, as the tape is still in the air.

### Named Rules
**The Only Stuck-On Things Lift Rule.** A shadow means an object is stuck to the wall (paper, tape, the swatch). Bands, reviews and text never take a shadow.

## Shapes

Every corner is square (0px radius); nothing on the page is rounded. Edges are either razor straight (swatch, bands, rules, cut line) or torn (the two ends of each tape strip). Silhouettes tilt slightly only where something is taped: notes at +1.2 degrees in the hero (+0.6 under 1000px) and -1 in the footer; tape at -1.5 (rating), -3 (note holders) and -4 degrees (section pins).

**The Torn Ends Rule.** Tape is the only shape with a ragged edge. Its ends are cut by an SVG mask (`--torn` and `--torn-r`): an 8px-wide zigzag polygon on the left and its mirror on the right, stretched to the strip's height, with a solid centre of `calc(100% - 15px)`.

## Components

### Tape (label and holder)
The world's only label and holder material. A blue strip with torn ends.
- **Shape:** no radius; both ends masked by the 8px torn-edge SVG (`--torn` left, `--torn-r` right) plus a solid centre gradient.
- **Colour:** Painter's Tape Blue fill, Tape Sheen 1px inset top edge, thin contact shadow.
- **As a label:** Permanent Marker text in Charcoal Ink, padding 0.55em 1.1em 0.5em. Used once, for the hero rating, tilted -1.5 degrees.
- **As a holder:** empty, `aria-hidden`, absolutely placed. On a note: 132 by 30px, centred over the top edge at -14px, tilted -3 degrees. On a group: a 96 by 26px pin at the top-left of the band (-12px, 22px in), tilted -4 degrees, over the group rule.

### Buttons: the painted swatch
A flat block of paint with a cut-in line, not a pill or a card.
- **Shape:** square (0px), inline-flex with a 0.6em gap for an optional 1em icon.
- **Primary:** Deep Swatch Green with white Barlow Condensed 600 caps, +0.06em, padding 0.95em 1.4em. A 1px white outline at 22% sits 5px inside the edge (`outline-offset: -5px`) as the cut-in line.
- **Hover:** a second coat of Second Coat Green rolls on from the left (background-size 0% to 100% over 0.45s on the out-expo ease), and the shadow deepens.
- **Focus:** 3px Painter's Tape Blue outline, 3px offset.
- **Sizes:** header 0.9rem with padding 0.75em 1em; default 1.05rem; hero and close 1.3rem.
- **Secondary action (call link):** no fill. Barlow Condensed 600 caps at 1.15rem, +0.04em, with a stroked phone icon (1.1em) in the current colour. Never styled as a second button.

### Taped note
A sheet of white paper taped to the wall: the hero review and the footer's "Hired us?" note.
- **Background:** Note Paper, no border, no radius.
- **Padding:** 44px top (room for the tape), clamp 22px to 36px sides, 28px bottom.
- **Tilt and lift:** rotated about 1 degree, with the taped-note shadow; a tape holder across the top centre.

### Review
Plain prose hanging off the cut line, not a card.
- **Header:** the reviewer's name (Title style, a nofollow link to their Google Maps profile, underline on hover) and five 15px ink stars, baseline-aligned, wrapping.
- **Text:** Body style, paragraphs kept as written, max 68ch. A rating with no text shows "Rated 5 stars, no written review." in italic Pencil Grey.
- **Footer:** Label style in Pencil Grey: month and year, then "· Google review".
- **Separation:** 34px vertical padding and a 1px Charcoal Ink divider at 14%; no divider after the last review in a group.

### Painted band
Each review group's colour chip, painted beside the cut line.
- **Background:** the group's band colour, set per section as the `--band` custom property.
- **Content:** group heading (Headline), a one-line lead in Charcoal Ink, then a stack of related links in Barlow Condensed 600 caps (8px gap).
- **Behaviour:** sticky at 64px from the top on wide screens; static and above the list under 820px.
- **Held by:** a tape pin at its top-left.

### Review index (24-mark tape measure)
A row of thin ticks in the header, one per review, that shows reading position.
- **Marks:** 6px wide, 18px tall, Charcoal Ink at 16%, 4px apart; every fifth is 24px tall, like a tape measure.
- **Current:** the review in view turns its mark Painter's Tape Blue and 28px tall (`aria-current="true"`), set by an IntersectionObserver over the middle band of the viewport.
- **Hover:** Pencil Grey.
- **Access:** the index is `aria-hidden` and its links are `tabindex="-1"`; it is a visual aid only. A "24 reviews" label sits beside it above 820px.

### Drop-cloth footer
The canvas the page ends on.
- **Background:** Drop Cloth with a fine woven texture: two 3px repeating line gradients (horizontal at 5% canvas-ink, vertical at 8% white).
- **Text:** Drop Cloth Ink; links in Drop Cloth Ink, except inside the white note (Charcoal Ink) and on the swatch (white).
- **Content:** the closing heading, one line, the swatch and call link; a taped note asking past clients for a Google or HomeStars review; then the business line and the honesty line that the page is published by Home Painters Pro and the reviews are copied from Google as written.

### Wall texture
The primed-wall ground is two wide repeating vertical gradients: white laps at up to 20% on a 520px cycle, and charcoal laps at 1.6% on a 740px cycle, so the roller passes never line up.

### Motion
One press-and-reveal per group, played once when the group scrolls into view from below (an IntersectionObserver adds `reveal`; a group already above the fold is not animated, so the default state is always visible).
- **Paint:** the band reveals top to bottom with `clip-path: inset(0 0 100% 0)` to `inset(0)` over 0.9s.
- **Press:** 0.45s later, the tape pin drops from 10px up and -9 degrees, with a lifted shadow, to its resting -4 degrees over 0.6s.
- **Ease:** `cubic-bezier(.16,1,.3,1)` for every transition (bands, tape, swatch coat, index marks).
- **Reduced motion:** no band or tape animation, no swatch transition, no smooth scrolling.

## Do's and Don'ts

### Do:
- **Do** hold and label things with tape: torn ends, Painter's Tape Blue, marker text, a small tilt (1.5 to 4 degrees).
- **Do** make the quote action the painted swatch, and keep it the only green fill.
- **Do** keep every corner square (0px) and every non-tape edge straight.
- **Do** set scanned text in Barlow Condensed caps and read text in Barlow, with reviews at max 68ch.
- **Do** hang reviews as prose off a 1px ink cut line, separated by 14% ink dividers.
- **Do** give each group its own muted paint-chip band and a tape pin.
- **Do** keep motion to one press-and-reveal per group on `cubic-bezier(.16,1,.3,1)`, and switch it off under `prefers-reduced-motion`.
- **Do** use Painter's Tape Blue for focus rings (3px, 3px offset).

### Don't:
- **Don't** box reviews as white cards in a grid or show gold stars; that is the contractor default this world refuses.
- **Don't** use Permanent Marker anywhere but on tape.
- **Don't** round corners or use pill buttons.
- **Don't** add a second filled button; the call is a plain caps link with an icon.
- **Don't** give shadows to bands, reviews or text; only notes, tape and the swatch lift off the wall.
- **Don't** put a label or kicker above a heading; each section is named by its own heading, and tape holds the band.
