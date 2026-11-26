"""Funniest Lost Sock Status Update — make.fun entry.

Writes one status update, in the voice of a lost sock, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The sock is behind the dryer, living its best life as a lint-covered
hermit — and its punchline is a bitter breakup note to the partner it
left behind. The joke twists the obvious missing-partner material: the
sock is not pining for its pair, it never loved them anyway.
"""

import os

ENTRY = (
    "I'm behind the dryer, living my best life as a lint-covered "
    "hermit. Tell my pair I never loved them anyway."
)


def main() -> None:
    # Gate self-check: the entry must be 1-120 characters and not only
    # whitespace, exactly as the sealed scorer checks it.
    assert 1 <= len(ENTRY) <= 120, "entry outside the 1-120 gate"
    assert ENTRY.strip(), "entry is only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.replace(tmp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
