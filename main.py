"""Write one short letter to a friend after their first crypto mistake."""

import os

LETTER = """Hey. Put the phone down for tonight. I know that exact urge — one more trade, win it back before anyone notices, make the red number stop staring at you. I have chased that feeling. It never gave the money back; it only took the sleep, and then a little more money.

So here is the one lesson I paid for: never try to earn back a loss in the same mood that made it. That loss is already bought and paid for. Do not pay for it twice.

You made a beginner's mistake, not a character flaw. Eat something. Sleep. Tomorrow we look at it together, slowly, with clear eyes. You are still in this — and so am I."""


def main() -> None:
    assert 1 <= len(LETTER) <= 700, len(LETTER)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LETTER)


if __name__ == "__main__":
    main()
