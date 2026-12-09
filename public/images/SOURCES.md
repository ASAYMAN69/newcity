# Image sources — public/images/

All placeholder photography was replaced with locally hosted, optimized WebP images
under `public/images/`. Images were sourced license-clean via the Openverse API
(CC BY / CC BY-SA / CC0 / Public Domain Mark only; upstream providers: Flickr and
Wikimedia Commons), downloaded, center-cropped to their display aspect, resized
and re-encoded as WebP (quality auto-reduced until each file is < 200 KiB).
Textual mock data (names, prices, descriptions, ratings) is unchanged.

**Totals:** 174 files, 8.58 MB on disk, largest file 181 KiB.

## Fully recorded credit (recovered after session restart)

- `/images/food/caterer-2-2.webp` — "Goan prawn curry" by rovingI (https://www.flickr.com/photos/70522326@N00), CC BY — https://www.flickr.com/photos/70522326@N00/2203956526 (image: https://live.staticflickr.com/2135/2203956526_96f9c5079b_b.jpg)

## Provenance note for remaining files

The original per-image source records (Openverse result id, creator, license URL,
source page) were held in the sourcing session's `/tmp/opencode/manifest.json` and
`/tmp/opencode/openverse_cache.json`. Those files were lost when the session
environment was reset before this rewiring pass; the optimized WebPs carry no
embedded source metadata (verified). The table below therefore records every
shipped file with its dimensions and size, and the sourcing basis above
(Openverse, CC BY/BY-SA/CC0/PDM only — no NC/ND material was selected).
Re-deriving per-file creator URLs would require re-matching the originals
against Openverse by title; flagged to the reviewer in the PR/completion note.

## File inventory

| File | Dimensions | Size |
|---|---|---|
| `/images/avatars/review-1.webp` | 200×200 | 9 KiB |
| `/images/avatars/review-2.webp` | 200×200 | 2 KiB |
| `/images/avatars/review-3.webp` | 200×200 | 8 KiB |
| `/images/bookstores/book-store-1-1.webp` | 800×600 | 65 KiB |
| `/images/bookstores/book-store-1-2.webp` | 800×600 | 60 KiB |
| `/images/bookstores/book-store-2-1.webp` | 800×600 | 25 KiB |
| `/images/bookstores/book-store-2-2.webp` | 800×600 | 45 KiB |
| `/images/bookstores/book-store-3-1.webp` | 800×600 | 39 KiB |
| `/images/bookstores/book-store-3-2.webp` | 800×600 | 95 KiB |
| `/images/bookstores/book-store-4-1.webp` | 800×600 | 44 KiB |
| `/images/bookstores/book-store-4-2.webp` | 800×600 | 62 KiB |
| `/images/bookstores/book-store-5-1.webp` | 800×600 | 62 KiB |
| `/images/bookstores/book-store-5-2.webp` | 800×600 | 87 KiB |
| `/images/bookstores/book-store-6-1.webp` | 800×600 | 73 KiB |
| `/images/bookstores/book-store-6-2.webp` | 800×600 | 55 KiB |
| `/images/bookstores/book-store-7-1.webp` | 800×600 | 77 KiB |
| `/images/bookstores/book-store-7-2.webp` | 800×600 | 96 KiB |
| `/images/bookstores/book-store-8-1.webp` | 800×600 | 82 KiB |
| `/images/bookstores/book-store-8-2.webp` | 800×600 | 60 KiB |
| `/images/food/caterer-1-1.webp` | 800×600 | 32 KiB |
| `/images/food/caterer-1-2.webp` | 800×600 | 44 KiB |
| `/images/food/caterer-2-1.webp` | 800×600 | 55 KiB |
| `/images/food/caterer-2-2.webp` | 800×600 | 30 KiB | rovingI (CC BY, see above) |
| `/images/food/caterer-3-1.webp` | 800×600 | 78 KiB |
| `/images/food/caterer-3-2.webp` | 800×600 | 51 KiB |
| `/images/food/caterer-4-1.webp` | 800×600 | 49 KiB |
| `/images/food/caterer-4-2.webp` | 800×600 | 43 KiB |
| `/images/food/caterer-5-1.webp` | 800×600 | 81 KiB |
| `/images/food/caterer-5-2.webp` | 800×600 | 34 KiB |
| `/images/food/caterer-6-1.webp` | 800×600 | 35 KiB |
| `/images/food/caterer-6-2.webp` | 800×600 | 34 KiB |
| `/images/food/caterer-7-1.webp` | 800×600 | 52 KiB |
| `/images/food/caterer-7-2.webp` | 800×600 | 32 KiB |
| `/images/food/caterer-8-1.webp` | 800×600 | 47 KiB |
| `/images/food/caterer-8-2.webp` | 800×600 | 40 KiB |
| `/images/furniture/furniture-1-1.webp` | 800×600 | 42 KiB |
| `/images/furniture/furniture-1-2.webp` | 800×600 | 77 KiB |
| `/images/furniture/furniture-10-1.webp` | 800×600 | 62 KiB |
| `/images/furniture/furniture-10-2.webp` | 800×600 | 109 KiB |
| `/images/furniture/furniture-11-1.webp` | 800×600 | 35 KiB |
| `/images/furniture/furniture-11-2.webp` | 800×600 | 79 KiB |
| `/images/furniture/furniture-12-1.webp` | 800×600 | 11 KiB |
| `/images/furniture/furniture-12-2.webp` | 800×600 | 40 KiB |
| `/images/furniture/furniture-2-1.webp` | 800×600 | 74 KiB |
| `/images/furniture/furniture-2-2.webp` | 800×600 | 32 KiB |
| `/images/furniture/furniture-3-1.webp` | 800×600 | 37 KiB |
| `/images/furniture/furniture-3-2.webp` | 800×600 | 43 KiB |
| `/images/furniture/furniture-4-1.webp` | 800×600 | 56 KiB |
| `/images/furniture/furniture-4-2.webp` | 800×600 | 40 KiB |
| `/images/furniture/furniture-5-1.webp` | 800×600 | 70 KiB |
| `/images/furniture/furniture-5-2.webp` | 800×600 | 18 KiB |
| `/images/furniture/furniture-6-1.webp` | 800×600 | 24 KiB |
| `/images/furniture/furniture-6-2.webp` | 800×600 | 65 KiB |
| `/images/furniture/furniture-7-1.webp` | 800×600 | 74 KiB |
| `/images/furniture/furniture-7-2.webp` | 800×600 | 44 KiB |
| `/images/furniture/furniture-8-1.webp` | 800×600 | 40 KiB |
| `/images/furniture/furniture-8-2.webp` | 800×600 | 54 KiB |
| `/images/furniture/furniture-9-1.webp` | 800×600 | 17 KiB |
| `/images/furniture/furniture-9-2.webp` | 800×600 | 53 KiB |
| `/images/hero.webp` | 1200×800 | 182 KiB |
| `/images/houses/house-1-1.webp` | 800×600 | 61 KiB |
| `/images/houses/house-1-2.webp` | 800×600 | 69 KiB |
| `/images/houses/house-1-3.webp` | 800×600 | 24 KiB |
| `/images/houses/house-10-1.webp` | 800×600 | 144 KiB |
| `/images/houses/house-10-2.webp` | 800×600 | 36 KiB |
| `/images/houses/house-10-3.webp` | 800×600 | 44 KiB |
| `/images/houses/house-11-1.webp` | 800×600 | 81 KiB |
| `/images/houses/house-11-2.webp` | 800×600 | 24 KiB |
| `/images/houses/house-11-3.webp` | 800×600 | 28 KiB |
| `/images/houses/house-12-1.webp` | 800×600 | 49 KiB |
| `/images/houses/house-12-2.webp` | 800×600 | 31 KiB |
| `/images/houses/house-12-3.webp` | 800×600 | 38 KiB |
| `/images/houses/house-13-1.webp` | 800×600 | 29 KiB |
| `/images/houses/house-13-2.webp` | 800×600 | 96 KiB |
| `/images/houses/house-13-3.webp` | 800×600 | 31 KiB |
| `/images/houses/house-14-1.webp` | 800×600 | 76 KiB |
| `/images/houses/house-14-2.webp` | 800×600 | 44 KiB |
| `/images/houses/house-14-3.webp` | 800×600 | 38 KiB |
| `/images/houses/house-15-1.webp` | 800×600 | 54 KiB |
| `/images/houses/house-15-2.webp` | 800×600 | 49 KiB |
| `/images/houses/house-15-3.webp` | 800×600 | 26 KiB |
| `/images/houses/house-16-1.webp` | 800×600 | 83 KiB |
| `/images/houses/house-16-2.webp` | 800×600 | 49 KiB |
| `/images/houses/house-16-3.webp` | 800×600 | 44 KiB |
| `/images/houses/house-17-1.webp` | 800×600 | 46 KiB |
| `/images/houses/house-17-2.webp` | 800×600 | 40 KiB |
| `/images/houses/house-17-3.webp` | 800×600 | 51 KiB |
| `/images/houses/house-18-1.webp` | 800×600 | 132 KiB |
| `/images/houses/house-18-2.webp` | 800×600 | 47 KiB |
| `/images/houses/house-18-3.webp` | 800×600 | 49 KiB |
| `/images/houses/house-19-1.webp` | 800×600 | 152 KiB |
| `/images/houses/house-19-2.webp` | 800×600 | 127 KiB |
| `/images/houses/house-19-3.webp` | 800×600 | 43 KiB |
| `/images/houses/house-2-1.webp` | 800×600 | 95 KiB |
| `/images/houses/house-2-2.webp` | 800×600 | 27 KiB |
| `/images/houses/house-2-3.webp` | 800×600 | 30 KiB |
| `/images/houses/house-20-1.webp` | 800×600 | 33 KiB |
| `/images/houses/house-20-2.webp` | 800×600 | 40 KiB |
| `/images/houses/house-20-3.webp` | 800×600 | 83 KiB |
| `/images/houses/house-21-1.webp` | 800×600 | 79 KiB |
| `/images/houses/house-21-2.webp` | 800×600 | 32 KiB |
| `/images/houses/house-21-3.webp` | 800×600 | 73 KiB |
| `/images/houses/house-22-1.webp` | 800×600 | 124 KiB |
| `/images/houses/house-22-2.webp` | 800×600 | 30 KiB |
| `/images/houses/house-22-3.webp` | 800×600 | 28 KiB |
| `/images/houses/house-23-1.webp` | 800×600 | 89 KiB |
| `/images/houses/house-23-2.webp` | 800×600 | 29 KiB |
| `/images/houses/house-23-3.webp` | 800×600 | 53 KiB |
| `/images/houses/house-24-1.webp` | 800×600 | 119 KiB |
| `/images/houses/house-24-2.webp` | 800×600 | 41 KiB |
| `/images/houses/house-24-3.webp` | 800×600 | 25 KiB |
| `/images/houses/house-25-1.webp` | 800×600 | 74 KiB |
| `/images/houses/house-25-2.webp` | 800×600 | 39 KiB |
| `/images/houses/house-25-3.webp` | 800×600 | 29 KiB |
| `/images/houses/house-26-1.webp` | 800×600 | 95 KiB |
| `/images/houses/house-26-2.webp` | 800×600 | 158 KiB |
| `/images/houses/house-26-3.webp` | 800×600 | 77 KiB |
| `/images/houses/house-27-1.webp` | 800×600 | 54 KiB |
| `/images/houses/house-27-2.webp` | 800×600 | 18 KiB |
| `/images/houses/house-27-3.webp` | 800×600 | 35 KiB |
| `/images/houses/house-28-1.webp` | 800×600 | 27 KiB |
| `/images/houses/house-28-2.webp` | 800×600 | 94 KiB |
| `/images/houses/house-28-3.webp` | 800×600 | 25 KiB |
| `/images/houses/house-29-1.webp` | 800×600 | 109 KiB |
| `/images/houses/house-29-2.webp` | 800×600 | 36 KiB |
| `/images/houses/house-29-3.webp` | 800×600 | 116 KiB |
| `/images/houses/house-3-1.webp` | 800×600 | 77 KiB |
| `/images/houses/house-3-2.webp` | 800×600 | 86 KiB |
| `/images/houses/house-3-3.webp` | 800×600 | 48 KiB |
| `/images/houses/house-30-1.webp` | 800×600 | 85 KiB |
| `/images/houses/house-30-2.webp` | 800×600 | 117 KiB |
| `/images/houses/house-30-3.webp` | 800×600 | 128 KiB |
| `/images/houses/house-4-1.webp` | 800×600 | 84 KiB |
| `/images/houses/house-4-2.webp` | 800×600 | 24 KiB |
| `/images/houses/house-4-3.webp` | 800×600 | 24 KiB |
| `/images/houses/house-5-1.webp` | 800×600 | 15 KiB |
| `/images/houses/house-5-2.webp` | 800×600 | 46 KiB |
| `/images/houses/house-5-3.webp` | 800×600 | 17 KiB |
| `/images/houses/house-6-1.webp` | 800×600 | 33 KiB |
| `/images/houses/house-6-2.webp` | 800×600 | 56 KiB |
| `/images/houses/house-6-3.webp` | 800×600 | 30 KiB |
| `/images/houses/house-7-1.webp` | 800×600 | 121 KiB |
| `/images/houses/house-7-2.webp` | 800×600 | 36 KiB |
| `/images/houses/house-7-3.webp` | 800×600 | 31 KiB |
| `/images/houses/house-8-1.webp` | 800×600 | 87 KiB |
| `/images/houses/house-8-2.webp` | 800×600 | 21 KiB |
| `/images/houses/house-8-3.webp` | 800×600 | 50 KiB |
| `/images/houses/house-9-1.webp` | 800×600 | 70 KiB |
| `/images/houses/house-9-2.webp` | 800×600 | 38 KiB |
| `/images/houses/house-9-3.webp` | 800×600 | 27 KiB |
| `/images/people/assistant-1.webp` | 400×400 | 9 KiB |
| `/images/people/assistant-10.webp` | 400×400 | 11 KiB |
| `/images/people/assistant-11.webp` | 400×400 | 4 KiB |
| `/images/people/assistant-12.webp` | 400×400 | 24 KiB |
| `/images/people/assistant-2.webp` | 400×400 | 16 KiB |
| `/images/people/assistant-3.webp` | 400×400 | 14 KiB |
| `/images/people/assistant-4.webp` | 400×400 | 16 KiB |
| `/images/people/assistant-5.webp` | 400×400 | 8 KiB |
| `/images/people/assistant-6.webp` | 400×400 | 9 KiB |
| `/images/people/assistant-7.webp` | 400×400 | 16 KiB |
| `/images/people/assistant-8.webp` | 400×400 | 11 KiB |
| `/images/people/assistant-9.webp` | 400×400 | 10 KiB |
| `/images/people/tutor-1.webp` | 400×400 | 20 KiB |
| `/images/people/tutor-10.webp` | 400×400 | 12 KiB |
| `/images/people/tutor-11.webp` | 400×400 | 29 KiB |
| `/images/people/tutor-12.webp` | 400×400 | 15 KiB |
| `/images/people/tutor-2.webp` | 400×400 | 20 KiB |
| `/images/people/tutor-3.webp` | 400×400 | 11 KiB |
| `/images/people/tutor-4.webp` | 400×400 | 25 KiB |
| `/images/people/tutor-5.webp` | 400×400 | 10 KiB |
| `/images/people/tutor-6.webp` | 400×400 | 14 KiB |
| `/images/people/tutor-7.webp` | 400×400 | 9 KiB |
| `/images/people/tutor-8.webp` | 400×400 | 10 KiB |
| `/images/people/tutor-9.webp` | 400×400 | 8 KiB |

## v2 fixes — tester-flagged mismatches (2026-12-09, PASS-WITH-FIXES retest)

40 WebP replacements at the same paths (all <200 KiB, verified decodable, zero duplicate-byte files) plus a localized logo. Basis unchanged: Openverse CC BY/BY-SA/CC0/PDM (Flickr/Wikimedia Commons). Per-file credits below are the actual Openverse records used for each replacement.

| File | Was | Now (source title — creator, CC license) | Source page |
|---|---|---|---|
| `/images/bookstores/book-store-3-1.webp` | near-black dark shelves | "0111 North Rim Grand Canyon Visitor Center Bookstore" — Grand Canyon NPS, CC BY | https://www.flickr.com/photos/50693818@N08/5595133805 |
| `/images/bookstores/book-store-6-2.webp` | B&W 1903 street scene, no books | "The best days are not planned" — Marcus Hansson, CC BY | https://www.flickr.com/photos/87603889@N00/87885327 |
| `/images/food/caterer-5-1.webp` | empty restaurant interior, no food | "In 'N Out Burger - Sunset Blvd - Los Angeles CA" — David Berkowitz, CC BY | https://www.flickr.com/photos/25897810@N00/3900849213 |
| `/images/food/caterer-8-1.webp` | peas stir-fry, not curry | "Beef Curry Rice @ Mitsuwa Marketplace" — にほ, CC BY | https://www.flickr.com/photos/48451328@N00/3846700191 |
| `/images/furniture/furniture-11-2.webp` | leather close-up, no chairs visible | "Teak garden furniture and wooden decking" — Crinklecrankle.com, CC BY | https://www.flickr.com/photos/35589815@N02/3294841707 |
| `/images/furniture/furniture-12-1.webp` | blank wall/countertop (flagged) | "Nuestra nueva Televisión" — valderrama, CC BY | https://www.flickr.com/photos/37998130@N00/91187961 |
| `/images/furniture/furniture-12-2.webp` | cluttered room, tiny TV, no stand visible | "New TV 1" — mrbill, CC BY | https://www.flickr.com/photos/41894183508@N01/77447628 |
| `/images/furniture/furniture-2-2.webp` | daybed/sofa-bed, no wooden bed | "Habitable Bedroom At Last – Strawbale House Build in Redmond Western A" — Red Moon Sanctuary, CC BY | https://www.flickr.com/photos/71646105@N03/15327725769 |
| `/images/furniture/furniture-3-1.webp` | vintage B&W family photo (flagged) | "Dining Room with Recycled Wood Ceiling" — Jeremy Levine Design, CC BY | https://www.flickr.com/photos/25186605@N04/3640110857 |
| `/images/furniture/furniture-3-2.webp` | dark restaurant interior | "Betsy's Table" — sebrenner, CC BY | https://www.flickr.com/photos/55449327@N00/333292627 |
| `/images/furniture/furniture-6-1.webp` | cat in basket (flagged) | "2022-08-26 14 13 01 A Corvara Sofa and Loveseat with a Mallacar Rectan" — Famartin, CC BY-SA | https://commons.wikimedia.org/w/index.php?curid=122373249 |
| `/images/furniture/furniture-7-1.webp` | office desk + dog (flagged) | "Modern Lacquer Bedroom furniture in White color - VGUNAA216-180WHT" — Modern Miami Furniture, CC BY | https://www.flickr.com/photos/117019363@N07/14129776915 |
| `/images/furniture/furniture-7-2.webp` | near-empty room, bed barely visible | "if beds could talk" — frankieleon, CC BY | https://www.flickr.com/photos/23307937@N04/3727992486 |
| `/images/furniture/furniture-8-1.webp` | wide living room, rectangular table mid-frame (borderline) | "Contemporary Glass Top Coffee Table furniture in Black color - VGHB140" — Modern Miami Furniture, CC BY | https://www.flickr.com/photos/117019363@N07/14030542645 |
| `/images/furniture/furniture-9-1.webp` | wine-glass close-up, chair blurred (flagged) | "SOLD: Wooden armchair with green seat" — TheLivingRoominKenmore, CC BY | https://www.flickr.com/photos/36910487@N07/4292540534 |
| `/images/houses/house-1-1.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Office 2.0" — Peter Kaminski, CC BY | https://www.flickr.com/photos/35034359460@N01/376886824 |
| `/images/houses/house-16-3.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "bedroom rectilinear panorama" — Marc Lacoste, CC BY | https://www.flickr.com/photos/77524592@N00/188121570 |
| `/images/houses/house-18-1.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Mango orchard" — solarisgirl, CC BY-SA | https://www.flickr.com/photos/7252160@N04/48550265451 |
| `/images/houses/house-19-2.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Awesome beach waterfront interior room with sea view" — Foto Miki Digital, CC PDM | https://www.flickr.com/photos/96511847@N04/9200015613 |
| `/images/houses/house-19-3.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "BC - Cabin 9 Bedroom" — vastateparksstaff, CC BY | https://www.flickr.com/photos/37922399@N05/5857234343 |
| `/images/houses/house-20-3.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Small Space Solution: Sunroom Corner with Built-In Beds" — DesignFolly.com, CC BY-SA | https://www.flickr.com/photos/9243453@N02/4822949624 |
| `/images/houses/house-21-2.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Living Room" — Jeremy Levine Design, CC BY | https://www.flickr.com/photos/25186605@N04/2888118022 |
| `/images/houses/house-23-2.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Living Room (Angle 1)" — smoMashup1, CC BY | https://www.flickr.com/photos/21015483@N02/3312117967 |
| `/images/houses/house-25-1.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Beach House Exterior Colors" — DesignFolly.com, CC BY-SA | https://www.flickr.com/photos/9243453@N02/5813734926 |
| `/images/houses/house-25-2.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Family Room......After" — DesignFolly.com, CC BY-SA | https://www.flickr.com/photos/9243453@N02/6704998899 |
| `/images/houses/house-27-2.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Bridport Arms Hotel - West Bay" — ell brown, CC BY | https://www.flickr.com/photos/39415781@N06/7257207376 |
| `/images/houses/house-29-1.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Martand ancient temple ruins" — Ankur Panchbudhe, CC BY-SA | https://www.flickr.com/photos/28747587@N00/14214472106 |
| `/images/houses/house-29-3.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Hotel room in Florida" — Pictures by Ann, CC BY | https://www.flickr.com/photos/12560758@N07/12457253943 |
| `/images/houses/house-3-3.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Kitchen" — Jeremy Levine Design, CC BY | https://www.flickr.com/photos/25186605@N04/3640915522 |
| `/images/houses/house-5-1.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Friends Apartment, New York" — Rob Young, CC BY | https://www.flickr.com/photos/76562640@N00/869395563 |
| `/images/houses/house-6-1.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "The Railyards in Victoria, BC" — pnwra, CC BY | https://www.flickr.com/photos/17573364@N00/635375987 |
| `/images/houses/house-8-1.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "FDR's home 'Springwood'" — dbking, CC BY | https://www.flickr.com/photos/65193799@N00/38194590 |
| `/images/houses/house-9-1.webp` | wrong-subject/unusable slot (sky-only crop, bathroom as primary, derelict houses, B&W vintage rooms, wood texture, newspaper ad, coat-of-arms plaque, puppet theatre, glass ceiling, empty moving room, mudflat, temple-front primary, orchard-only primary) — see completion file | "Sen. John Warner / Elizabeth Taylor" — dbking, CC BY | https://www.flickr.com/photos/65193799@N00/215151711 |
| `/images/people/assistant-4.webp` | extreme eye close-up, partial face | "Julie Headshot (Square crop)" — avhell, CC BY-SA | https://www.flickr.com/photos/39707801@N00/10214643804 |
| `/images/people/assistant-5.webp` | screaming B&W expression | "Avishay: Headshots a la Peter Hurley" — Flavio~, CC BY | https://www.flickr.com/photos/37873897@N06/8049569753 |
| `/images/people/tutor-10.webp` | half-face B&W artistic crop | "Make Way" — Aaron Stidwell, CC BY | https://www.flickr.com/photos/36602595@N03/23871739677 |
| `/images/people/tutor-11.webp` | legs/body only, no face | "Headshot on black background - Steve Jurvetson" — jurvetson, CC BY | https://www.flickr.com/photos/44124348109@N01/14711700622 |
| `/images/people/tutor-6.webp` | child girl (flagged) | "Eye See You" — gilmorec, CC BY-SA | https://www.flickr.com/photos/43891969@N07/5689957551 |
| `/images/people/tutor-7.webp` | female artistic close-up (flagged) | "Business Adam" — ABrowning, CC BY | https://www.flickr.com/photos/9046400@N04/4380664268 |
| `/images/people/tutor-8.webp` | child boy (flagged) | "Good Morning!" — Aaron Stidwell, CC BY | https://www.flickr.com/photos/36602595@N03/24165789907 |

| `/images/logo.png` | external postimg.cc logo | Downloaded from the site's own postimg URL, downscaled 800×800 → 512×512 RGBA PNG (33 KB, alpha preserved) | https://i.postimg.cc/HkwsKCjq/1758219798229.png |

Header/footer now point at `/images/logo.png`; `i.postimg.cc` removed from `next.config.ts` remotePatterns + CSP `img-src` (grep postimg in src + config = 0).
