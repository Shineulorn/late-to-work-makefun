"""Late-to-work excuse entry for make.fun.

Writes one funny excuse line to /output/entry.txt.
"""
import os

# Said to the boss, deadpan, no elaboration.
ENTRY = 'I left early, but my GPS took "avoid traffic" personally and routed me through a corn maze.'
MAX_CHARS = 160


def main():
    assert 0 < len(ENTRY) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
