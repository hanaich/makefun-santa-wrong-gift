"""Santa's Funniest Excuse for the Wrong Gift — make.fun one-liner entry.

Writes one funny English line, in Santa's own cheerful, flustered voice,
excusing the wrong gift, with the twist landing in the last few words.
Gate: /output/entry.txt, UTF-8, 1-200 characters, not only whitespace.
"""

import os

# Final line, picked from an 8-candidate shortlist (see README):
# Santa's cheerful, flustered voice up front ("Ho ho—sorry, kiddo!"),
# a clear wrong-gift excuse (misread the list by starlight), a pony/phony
# pun in the middle, and the visual twist saved for the last few words.
LINE = (
    "Ho ho—sorry, kiddo! I read your list by starlight and 'a pony' "
    "looked like 'a phony,' so that horse is Blitzen in a wig."
)


def main() -> None:
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    LINE.encode("utf-8")  # must be valid UTF-8 text

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)} chars")


if __name__ == "__main__":
    main()
