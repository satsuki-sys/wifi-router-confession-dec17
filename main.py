"""One line: your Wi-Fi router finally confesses.

Construction: the confession lands in the first six words -- killing the
finale is deliberate, not a failure. The rest is the specific grudge only
the box that carried every movie night would hold: the TV gets thanked
for the film the router delivered, and the router gets kicked for the
buffering. Two parallel clauses (thank/kick, movie/buffering) keep it
deadpan and readable in two seconds, and the punch word sits last.

Revision: cut the apologetic v1 ("ignored in the corner... just to feel
seen") down to the thank/kick contrast. Shorter, meaner, and the motive
is now concrete instead of sentimental.
"""

import os

LINE = (
    "I kill the finale on purpose: you thank the TV for the movie "
    "and kick me for the buffering."
)

assert 1 <= len(LINE) <= 280


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
