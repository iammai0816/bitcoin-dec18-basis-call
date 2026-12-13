"""One-line Bitcoin price call for Friday Dec 18.

Spot was $47,812 when this was drafted (Dec 13). The call sits slightly
below spot: the single reason is basis-trade unwinding. When the futures
premium over spot shrinks, cash-and-carry desks close the trade by selling
the spot leg, which turns every relief bounce into supply.
"""

import os

ENTRY = (
    "Bitcoin $47,380 on Dec 18: shrinking futures premiums force "
    "cash-and-carry desks to unwind by selling spot, capping every relief bounce."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    assert "$47,380" in ENTRY and "Dec 18" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
