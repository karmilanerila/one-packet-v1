"""One packet, one genius upgrade: write one sentence to /output/entry.txt.

The sentence names a single real upgrade and earns each clause: the
exact amount, the off-heat whisk that keeps the emulsion from
splitting, the thin salty soup it replaces, and the glossy, tangy
cream clinging to every springy strand that it becomes.
"""

import os


def build_sentence() -> str:
    upgrade = "Whisk a tablespoon of Kewpie mayo into the hot broth off the heat"
    transformation = "thin, salty soup becomes a glossy, tangy cream"
    payoff = "clinging like tonkotsu to every strand."
    return " and ".join([upgrade, transformation]) + ", " + payoff


def check_sentence(sentence: str) -> bytes:
    """Return the exact UTF-8 bytes, refusing anything off-brief."""
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must stay on one line")
    if not sentence.strip():
        raise ValueError("sentence must not be only white space")
    if not 1 <= len(sentence) <= 180:
        raise ValueError(f"sentence must be 1-180 characters, got {len(sentence)}")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence")
    return sentence.encode("utf-8")


def main() -> None:
    payload = check_sentence(build_sentence())

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(payload)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
