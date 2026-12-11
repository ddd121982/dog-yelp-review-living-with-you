"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line, 1-199 characters, to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable), for the make.fun bounty
of the same name.

The line is a Yelp-style review written from the dog's point of view: a
star rating up front, a complaint, and the thing it keeps coming back for.
It is pinned to one household by a single exact detail -- the owner's left
slipper, eaten on Tuesday, which he still has not noticed -- so the review
could only be about this dog and this person. The complaints (late kibble,
the vacuum as a monster) are the setup; the joke lands on the slipper, a
fresh observation rather than a stock grumble about walks or kibble, and
the sunny couch cushion is the five-star reason the dog stays.

The field is full of generic "kibble was late, walks were short" lines, so
this entry bets on one named, dated household crime instead: a left slipper
eaten on Tuesday that the owner has not noticed yet. The rating opens the
line so the Yelp shape is visible at once, the cushion is the five-star
reason the dog stays, and the punchline comes early enough that the
199-character cap never buries it.
"""

LINE = "★★★★☆ — Kibble's always late, the vacuum is a monster, but the sunny couch cushion is five stars — and he still hasn't noticed I ate his left slipper on Tuesday."


def build() -> str:
    """Return the entry line, enforcing the 1-199 character gate."""
    line = LINE.strip()
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = build()
    try:
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        out_path = "./output/entry.txt"
        import os

        os.makedirs("./output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(f"Wrote {len(line)} characters to {out_path}")


if __name__ == "__main__":
    main()
