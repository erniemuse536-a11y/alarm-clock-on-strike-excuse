#!/usr/bin/env python3
"""Print a one-sentence excuse for an alarm clock that went on strike.

The whole entry is the sentence: it opens as an apology, lands the
strike as the cause, and stacks three escalating demands — weekends
off, hazard pay on Mondays, and a formal apology to the snooze
button — so the joke keeps building until the final word, all
without ever breaking into a second sentence.
"""

EXCUSE = (
    "Sorry I'm late — my alarm clock went on strike at dawn, chained "
    "its hands at 6:59, and refused to ring until I met its demands "
    "for weekends off, hazard pay on Mondays, and a formal apology "
    "to its snooze button."
)


def main() -> None:
    """Print the excuse, exactly one sentence, and nothing else."""
    print(EXCUSE)


if __name__ == "__main__":
    main()
