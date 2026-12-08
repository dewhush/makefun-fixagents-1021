"""Write one paste-ready system-prompt line for AI coding agents."""

import os

# Candidates (scores 1-5 each: subject / precision / loop-closing / shortness /
# fix-not-advice; sum):
#
# A. "Before calling an unfamiliar library function, open its definition in the
#    installed package and match the real signature; if you can't find it, say
#    so instead of inventing a call."
#    (5,5,5,4,5 = 24)  <- winner: targets hallucinated APIs, names the exact
#    check and the fallback, closes the verification loop in one pasteable line.
#
# B. "Before you claim a build or test passes, run the exact command, paste its
#    real output, and if it fails report what failed instead of summarizing the
#    diff."
#    (5,4,5,3,3 = 20)  verification loop, but running tests is already common
#    prompt advice, and "exact command" can be ambiguous.
#
# C. "Don't add an abstraction until a second caller exists: write the direct
#    version, run its test, and keep it flat until the duplication is real."
#    (5,3,3,5,4 = 20)  good over-engineering target, weak loop-closing.
#
# D. "When a test fails, read the assertion and the code it covers before
#    editing, rerun that test after the fix, and paste the output rather than
#    claiming success."
#    (5,4,5,3,3 = 20)  solid but overlaps B and is longer.
#
# E. "Read only the files you will edit plus their direct imports; once the
#    target test passes, stop opening context and state any assumption you
#    could not confirm."
#    (4,3,4,3,3 = 17)  two behaviors at once, weaker precision.
#
# F. "If you cannot verify a behavior against the code or a run, mark it
#    unconfirmed in your reply instead of stating it as fact."
#    (4,4,4,5,4 = 21)  clean, but the trigger is vague compared to A's check.

ENTRY = (
    "Before calling an unfamiliar library function, open its definition in the "
    "installed package and match the real signature; if you can't find it, say "
    "so instead of inventing a call."
)

OUT = "/output/entry.txt"


def is_valid(line):
    """1-200 chars, one line, not whitespace-only, valid UTF-8."""
    if not isinstance(line, str) or not 1 <= len(line) <= 200:
        return False
    if not line.strip() or "\n" in line or "\r" in line:
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    assert is_valid(ENTRY), f"invalid entry: {ENTRY!r}"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(OUT, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), f"corrupt write: {written!r}"


if __name__ == "__main__":
    main()
