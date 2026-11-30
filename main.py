"""One-Line Language Roast entry for make.fun bounty
u-kiencx-one-line-language-roast-2f3f1500.

Writes the winning roast line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Candidate selection (head-to-head, judged in the judge brief's order:
1. language clear from the words alone, 2. funnier on first read,
3. fresher, 4. truer to the language, 5. tighter, punch in the last
few words; punching the language beats punching its people):

1. Rust (95 chars): "Rust's borrow checker looked at my code, my
   lifestyle, and my choices, then rejected all three."
2. Go (87 chars): "Go's error handling is just writing if err != nil
   until the function is mostly apology."
3. JavaScript (103 chars): "JavaScript lets you add a number to a
   string and calls the result math, then bills you for the therapy."
4. C (92 chars): "C gives you enough rope to hang yourself, then
   segfaults while you are still tying the knot."
5. Haskell (90 chars): "Haskell programmers write code that never
   runs, then explain why that is the entire point."
6. Java (67 chars): "Java makes you write a FactoryFactory before it
   lets you say hello."
7. PHP (73 chars): "PHP's best practice is rewriting the whole thing
   in a different language."

Head-to-head verdicts:
- Rust vs Go: Rust wins. Both name a true, specific quirk, but Rust's
  triple escalation (code, lifestyle, choices) is a fresher twist with
  the punch packed into the last two words; Go's "if err != nil" gag
  is a well-worn observation every Go dev has heard.
- Rust vs Haskell: Rust wins. Haskell's "code that never runs" is a
  known lazy-evaluation gag and it punches the programmers, which the
  brief marks weaker; Rust punches the borrow checker itself.
- Rust vs JavaScript: Rust wins on freshness. JS type-coercion
  ("number + string") is the oldest JS joke in the book.
- Rust vs C: Rust wins on freshness. The rope-and-segfault gag is the
  oldest C joke in the book.
- Rust vs Java: Rust wins on freshness. FactoryFactory is a recycled
  favourite from a decade of Java jokes.
- Rust vs PHP: Rust wins on truth and humour. "Rewrite it in another
  language" is a generic jab that could fit any disliked language,
  while the borrow checker rejecting code is unmistakably Rust.

WINNER: candidate 1 (Rust). It is the only line that is simultaneously
specific (borrow checker), fresh (escalation to lifestyle and choices),
funny on first read, and tight, with the punch in the final words.

Revision note (coordinator, after the builder's first draft): the
draft validated the line but never checked for stray leading or
trailing whitespace, so a copy-paste slip could have shipped a padded
line; validate() now rejects that too. The winning line itself is
unchanged: the revision only hardens the gate around it.
"""

import os
import stat

LINE = "Rust's borrow checker looked at my code, my lifestyle, and my choices, then rejected all three."

MAX_CHARS = 160


def validate(line):
    """Check the line meets the gate: 1-160 chars, one line, no newline."""
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("line is %d chars, over the 160 limit" % len(line))
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\u2014" in line:
        raise ValueError("line must not contain an em dash")
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    # Verify what was actually written, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError("verification failed: file content differs from LINE")
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise ValueError("verification failed: file mode is %o" % mode)
    print("wrote %d chars to %s" % (len(written), path))


if __name__ == "__main__":
    main()
