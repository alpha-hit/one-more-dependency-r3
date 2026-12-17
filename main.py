"""Just One More Dependency -- final-round entry.

Brief: the funniest single line an AI agent can give for needing just
one more dependency, judged on subject, punchline, a fresh angle on
install bloat / transitive chains / the tiny helper, and tightness.

Round history: round 1 ranked 110 of 3438 with an abandoned-package,
shared-custody angle; round 2 ranked 331 of 4117 with a transitive
alibis angle that the neighbouring field had saturated. This final
returns to the round-1 emotional specificity -- a tiny abandoned
helper and the agent as the one who showed up -- with a new twist.

Three original variants drafted in this session:
1. "Nobody has touched this 9-line helper since 2019, but I show up
   every build with a lockfile and a little ceremony, because
   somebody has to remember its birthday."
   Rejected: sweet, but the ceremony image takes two beats to land
   and the excuse for installing it stays implicit.
2. "It's 11 lines, abandoned since 2018; I fed it once in CI and it
   followed my lockfile home, so now I'm its emergency contact."
   Chosen: concrete size and year, stray-animal custody in one image,
   and the punchline (emergency contact) lands last and tight.
3. "It's a 7-line orphan from 2020; the other 214 packages ignore
   it, so I keep it pinned where I can see it, like a porch light."
   Rejected: the porch-light image is pretty but static, and the
   214-strangers count is the field's most-used number.
"""

import os

LINE = (
    "It's 11 lines, abandoned since 2018; I fed it once in CI and it "
    "followed my lockfile home, so now I'm its emergency contact."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "output.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
