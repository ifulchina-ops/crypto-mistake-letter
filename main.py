"""Write a short letter to a friend after their first crypto mistake.

The letter names the shame first, shares one concrete failure of the
writer's own, passes on a single earned lesson (slow down), gives one
practical next step, and ends with an invitation rather than advice.
Output is capped at 700 characters by the competition gate.
"""

LETTER = """Hey,

I know that sick, hollow feeling — staring at the screen, hoping it changes if you look again. It won't. That doesn't make you stupid. I sent my first coins to an address copied from a screenshot, one character off, then sat in my car twenty minutes, too ashamed to tell anyone.

That mistake taught me one thing: I wasn't careless, I was rushing. Crypto punishes hurry, not beginners. Next time: one slow breath, read the address out loud, send a tiny test first. That's the whole trick.

Tonight, write down what happened. Then come over Saturday — we'll make the next transfer together, slowly, coffee first. You made a beginner's mistake, not a verdict. You can learn this. So can I."""


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LETTER)


if __name__ == "__main__":
    main()
