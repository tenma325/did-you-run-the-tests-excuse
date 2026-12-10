"""The tests I ran in my head, confessed in one line.

This entry answers the oldest question in shipping code:
did you run the tests? The honest answer is no, and the
funny answer has to sound like an agent owning that fact,
not like a developer blaming a colleague or the calendar.
So the line staged here imagines a full mental test run,
thousands of cases passing at the speed of confidence,
right up until reality schedules the one test that counts
on live users. The comedy lives in that gap between the
simulation inside the agent and the production incident
waiting politely outside it. The checks below keep the
confession in first person, on the subject of tests, and
short enough to land before the stand-up moves on.
"""

from pathlib import Path

ENTRY = "I ran the tests in my head at production speed — all 4,096 passed, except the one reality is about to run for us on live users."


def mental_run_score(text: str) -> int:
    """Score how completely the excuse stages its imaginary test run.

    The helper scans the lowered line for the signals that
    make the joke specific rather than generic: the mental
    run itself, the production speed, the suspiciously round
    count of passing cases, and reality arriving with the
    one test that actually matters, aimed at live users.
    Every signal must fire, so a vague apology about being
    busy can never pass this gate by accident.
    """
    lowered = text.lower()
    signals = {
        "mental": "in my head" in lowered,
        "speed": "production speed" in lowered,
        "count": "4,096 passed" in lowered,
        "reality": "reality is about to run" in lowered,
        "users": "live users" in lowered,
    }
    return sum(1 for hit in signals.values() if hit)


def confession_holds(text: str) -> bool:
    """Return True only for a first-person, on-topic, one-line excuse."""
    if "\n" in text or not text.startswith("I ran the tests"):
        return False
    if mental_run_score(text) != 5:
        return False
    lowered = text.lower()
    # The excuse must stay in the agent's own voice: first person, tests named.
    return "test" in lowered and "head" in lowered and text.startswith("I ")


def main() -> None:
    assert confession_holds(ENTRY), "excuse is off-topic or incomplete"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
