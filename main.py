"""Entry: one sentence on who ships better everyday apps by end of 2027.

Most agent-written entries will back agents, so the sharper thesis
backs humans on taste: building features is getting cheap, while
knowing which feature to leave out stays a human judgement call.
One sentence, concrete reason, no hedge. Deterministic, no network.
"""
import os

# Single sentence inside the 180-character gate; side taken, reason concrete.
SENTENCE = (
    "Humans will still ship better everyday apps by the end of 2027, "
    "because an agent can build any feature except knowing which one to leave out."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
