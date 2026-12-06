#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.

Candidates considered (round 1). The brief: one line, at most 199
characters, an alarm clock's resignation letter to the owner who keeps
hitting snooze. It must work as a real resignation - a grievance, a
last day or a handover note - in the clock's own voice, the humour
coming from how seriously the clock takes its job. The judge weighs
conviction first, then comic timing, then originality, then economy:
  - "Effective immediately, I resign: five years of 6 a.m. alarms, 4,000 snoozes, and not once a thank-you - the snooze button can do my job now."
    Has grievance and handover, but "effective immediately" plus a
    stat list reads like a form, and the clock's voice is flat.
  - "I hereby resign as your alarm clock, effective today: you have hit snooze 11,000 times, so consider this my two weeks' notice, served eleven thousand times over."
    Clever notice joke, but it repeats the same number twice and has
    no handover; the punchline is the arithmetic, not the clock.
  - "After nine years of being screamed at before sunrise, I resign - my last day is today, and the snooze button has agreed to take over, since it already does all the work."
    Picked: grievance (screamed at before sunrise), last day
    (today), handover (the snooze button takes over) - all three
    resignation beats in one line, in a weary, dead-serious clock
    voice, with the sting saved for the end. 169 characters.
  - "This is my resignation: I rang faithfully every morning at 6 a.m. and you thanked me by slamming me daily - my replacement is the sun, good luck."
    Good voice and a funny replacement, but no last day, and "the
    sun" as replacement is a gag rather than a handover.
  - "Dear owner: I quit. Six years, 2,190 sunrises ruined by your snooze habit - my final shift ends tonight, and I leave the snooze button my entire pension."
    Has all three beats, but "my entire pension" is a second joke
    competing with the handover, and the line runs long.
"""

import os

ENTRY = "After nine years of being screamed at before sunrise, I resign \u2014 my last day is today, and the snooze button has agreed to take over, since it already does all the work."


def main():
    # One line, 1-199 characters per the sealed gate; fail loudly
    # rather than write an entry the scorer would reject.
    if not 1 <= len(ENTRY) <= 199:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-199")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
