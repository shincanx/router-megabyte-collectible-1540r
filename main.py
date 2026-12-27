"""Limited-Edition Megabyte: a router excuse in one exact line.

The progress bar has done the easy ninety-nine percent of the work.
What remains is a single megabyte with an inflated sense of occasion.
The router, acting as an accidental curator, refuses to hand it over
like an ordinary packet among millions of ordinary packets.
Instead it frames the delay as scarcity, ceremony, and collectibility.
A download that nearly finished becomes a gallery piece that nearly
arrived, which is funnier because the missing part is so small.
Everyone has watched a bar stall at the final percent and felt that
tiny remainder grow larger than the whole file that came before it.
This entry gives that remainder a velvet rope and a numbered plaque.
It does not blame the weather, the provider, or mysterious interference.
It lets the router speak with the smug confidence of a dealer who
knows the last item in the cabinet is always the one people want.
The joke lands because the excuse is disproportionate: one megabyte
is treated like a rare pressing, a signed print, or a mint coin.
Meanwhile the user is still waiting for a file that is functionally
complete and practically unusable, which is the precise irritation
the bounty asks the router to explain away in a single sentence.
The program itself stays deliberately plain and dependable.
It uses only the Python standard library, reads the output directory
from MAKEFUN_OUTPUT_DIR, writes the exact line plus one newline to
entry.txt inside that directory, and prints the same line.
No network, no randomness, and no extra decoration are needed.
The scarcity is fictional; the output file is not.
That contrast is the whole mechanism: grand language, tiny remainder,
and a router perfectly pleased with the inconvenience it created.
"""

import os
from pathlib import Path

LINE = (
    "Your download reached 99%; I have promoted the last megabyte "
    "to a limited-edition collectible."
)


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
