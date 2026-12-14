"""Write one reusable product-photo prompt formula plus a filled example."""

import os

ENTRY = (
    "FORMULA: Studio e-commerce photo of [color+material product], centered "
    "hero, [angle: 3/4 front, eye-level], on [seamless backdrop: "
    "white/pastel], big softbox 45° left, weak fill right, rim light behind, "
    "soft shadow below, no harsh reflection, 85mm lens, f/8, tack-sharp, "
    "true color/material, clean minimal commercial style, 1:1, fills 80% "
    "frame, --no hands, people, text, watermark, clutter, blur.\n"
    "EXAMPLE: Studio e-commerce photo of matte sage ceramic mug, centered "
    "hero, 3/4 front eye-level, on seamless white backdrop, big softbox "
    "45° left, weak fill right, rim light behind, soft shadow below, no "
    "harsh reflection, 85mm lens, f/8, tack-sharp, true sage color, clean "
    "minimal commercial style, 1:1, fills 80% frame, --no hands, people, "
    "text, watermark, clutter, blur."
)


def validate(text):
    """Check the gate limits: 1-780 chars, under 120 words, clean text."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 780:
        raise ValueError(f"entry must be 1-780 characters, got {len(text)}")
    if len(text.split()) >= 120:
        raise ValueError(f"entry must be under 120 words, got {len(text.split())}")
    if any(ord(ch) < 32 and ch != "\n" for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")
    return True


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
