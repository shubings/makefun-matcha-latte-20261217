#!/usr/bin/env python3
"""Write the iced matcha latte recipe entry (deterministic, stdlib only).

Every quantity is in grams. The text is fixed: same bytes on every run,
so the two graded executions always agree.
"""

import os

ENTRY = """The Perfect Iced Matcha Latte (grams)
Whisking: sift 4g matcha + 12g sugar, add 60g water at 75C, whisk
in a fast W for 30 seconds until glossy and lump-free. Above 80C,
matcha turns bitter.
Fill a glass with 150g ice, pour in 180g cold milk.
Layering: pour the matcha slowly over a spoon's back so it floats
as a green band; stir before drinking.
Tip: whisk 1:15 matcha:water, then 1:3 concentrate:milk - bold,
never watery.
"""


def output_path():
    """Prefer the harness output dir, then /output, then the cwd."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    # Try the preferred path first; if that directory turns out not to
    # be writable after all, fall back to ./entry.txt instead of dying
    # with no entry written.
    candidates = [output_path(), os.path.join(os.getcwd(), "entry.txt")]
    last_error = None
    for path in dict.fromkeys(candidates):
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(ENTRY)
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
