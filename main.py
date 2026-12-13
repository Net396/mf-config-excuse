"""Entry: funniest excuse for a 400-line config to print hello world.

The joke: the config is not for the greeting, it is insurance
against the inevitable 3 a.m. change request.
"""
import os

TEXT = (
    "Hello World was one line; the other 399 are so production can "
    "change it to 'Hi' at 3 a.m. without paging me awake."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 200, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
