# Design

Visual system captured in the 2026-12-09 impeccable rebuild (branch `feat/ui-rebuild-impeccable`). Tokens live in `src/app/globals.css` as HSL channels consumed by `tailwind.config.ts`; fonts load via `next/font/google` in `src/app/layout.tsx`.

## Scene sentence

A family arriving in Dhaka with two suitcases, standing in a bright flat lobby at noon, tired and hopeful on their phone, needs to find a home they can picture living in before evening. Sunlit paper by day; lamplit warm espresso by night.

## Color strategy

Committed, with one drenched moment. Warm paper neutrals tinted toward ochre (hue ~36), terracotta primary (hue ~13) carries prices, links, and the CTA block, marigold accent (hue ~37) punctuates ratings and underlines. Reference lane: hand-painted Dhaka rickshaw signage and terracotta brick, deliberately not the teal/blue "housing" reflex, not navy/gold finance, not editorial cream.

### Tokens (HSL channels)

| Token | Light | Dark |
|---|---|---|
| background | 36 48% 95.5% | 22 22% 11% |
| foreground | 22 32% 17% | 36 42% 90% |
| card | 38 55% 98% | 22 20% 15% |
| primary | 13 68% 40% | 15 72% 62% |
| primary-foreground | 38 60% 97% | 22 40% 12% |
| secondary | 34 42% 86% | 24 18% 21% |
| muted | 36 38% 89% | 24 18% 21% |
| muted-foreground | 26 28% 36% | 32 22% 72% |
| accent | 37 88% 50% | 37 88% 58% |
| accent-foreground | 24 45% 14% | 24 45% 13% |
| destructive | 8 62% 42% | 8 65% 58% |
| border / input | 33 32% 79% | 26 16% 27% |
| ring | 13 68% 40% | 15 72% 62% |
| radius | 0.5rem | 0.5rem |

Contrast (computed, HSL to relative luminance): light fg/bg 12.9, muted-fg/bg 5.9, primary-fg/primary 5.8, primary/bg 5.6; dark fg/bg 14.0, muted-fg/bg 8.9, primary-fg/primary 5.7, primary/bg 5.9. All text pairs AA in both themes.

## Typography

- Display/headline: **Bricolage Grotesque** (600-800) via `--font-display`. Characterful grotesque with hand-made energy; headlines step ≥1.25x.
- Body: **Hind Siliguri** (400-700) via `--font-body`. Humanist, warm, and natively covers the Bengali taka sign ৳ used in every price. No Inter.
- Headings carry `font-headline`; `CardTitle` defaults to it. Body line length capped by existing `max-w-2xl` intros (≤65ch).

## Components & layout

- Flat cards: 1px warm border, no drop shadows, `rounded-lg`; hover deepens the border and nudges the photo, never lifts into blur. Cards exist because listings genuinely are cards; no nested cards.
- Solid sticky header and filter bars (no backdrop blur glass).
- Icon chips: warm sand squares (`rounded-lg bg-secondary`), terracotta glyphs.
- The CTA section is the single drenched surface: solid terracotta both themes.
- Absolute bans enforced: no gradient text, no side-stripe borders, no decorative glass, no hero-metric template, no em dashes in new copy (no copy changed at all in the rebuild).
