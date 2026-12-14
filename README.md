[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/nguyenhuong74/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/nguyenhuong74/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

# The Product Photo Prompt Formula

One reusable fill-in AI image prompt formula for turning any small product
into a studio-quality e-commerce photo, plus one filled example. The entry
text is 769 characters and 110 words.

> FORMULA: Studio e-commerce photo of [color+material product], centered hero, [angle: 3/4 front, eye-level], on [seamless backdrop: white/pastel], big softbox 45° left, weak fill right, rim light behind, soft shadow below, no harsh reflection, 85mm lens, f/8, tack-sharp, true color/material, clean minimal commercial style, 1:1, fills 80% frame, --no hands, people, text, watermark, clutter, blur.
> EXAMPLE: Studio e-commerce photo of matte sage ceramic mug, centered hero, 3/4 front eye-level, on seamless white backdrop, big softbox 45° left, weak fill right, rim light behind, soft shadow below, no harsh reflection, 85mm lens, f/8, tack-sharp, true sage color, clean minimal commercial style, 1:1, fills 80% frame, --no hands, people, text, watermark, clutter, blur.

## How the formula works

Only three slots change per product, each a 1–2 word swap: the
`[color+material product]`, the `[angle]` (default 3/4 front, eye-level),
and the `[seamless backdrop]` color (default white, pastel as the variant).
Every other photographic decision is locked with a concrete default so the
seller never guesses: lighting (big softbox 45° left, weak fill right, rim
light behind), shadow and reflection handling (soft shadow below, no harsh
reflection), lens and aperture (85mm, f/8, tack-sharp), color/material
accuracy (true color/material), style (clean minimal commercial), framing
(centered hero, 1:1, fills 80% of frame), and a negative prompt
(`--no hands, people, text, watermark, clutter, blur`). The example resolves
every slot for a matte sage ceramic mug into a scene that could be shot as
written.

## Run

```sh
python3 main.py
```

This validates the entry text and writes it, followed by a newline, to
`/output/entry.txt`. Validation checks the text is non-blank UTF-8 of
1–780 characters, under 120 words, with no control characters. Standard
library only; no network, no dependencies.
