"""make.fun bounty entry: what you'd do with your last $100, in one line.

Writes a single 1-280 char line to /output/entry.txt.
"""

OPENING = "I'd spend my last $100 on a secondhand bike and a lock, "
REASON = "because a bus pass only rents the road while a bike owns it — "
PAYOFF = "and the first ride home, wind in my face, would feel like getting paid to be free."


def build_entry() -> str:
    segments = [OPENING, REASON, PAYOFF]
    text = "".join(segments)
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    return text


def main() -> None:
    text = build_entry()
    with open("/output/entry.txt", "w") as f:
        f.write(text)


if __name__ == "__main__":
    main()
