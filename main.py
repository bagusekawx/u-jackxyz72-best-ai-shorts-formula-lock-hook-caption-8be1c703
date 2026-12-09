"""lock_hook_caption — a deterministic, rerunnable formula for AI Shorts.

Run it and you get the whole playbook: the 2-second hook, the caption
system, and the retention mechanics. Same input, same output, every day.
"""

import sys

SHORTS_PLAYBOOK = """AI SHORTS FORMULA — LOCK, HOOK, CAPTION
Rerun this every morning. Pick one topic, fill the blanks, ship by noon.

1. THE 2-SECOND HOOK
Opening frame: your face or the object filling 80% of the frame, mid-action,
never a logo, never a wide empty room.
First line — spoken AND on screen, word for word:
  "Stop doing [X] — do [Y] instead, here's why."
Open loop: end the first sentence on an unfinished promise:
  "...and the third one is the one nobody tells you."
Rule: if the hook does not name the viewer's problem in 2 seconds, reshoot.

2. CAPTION SYSTEM
- One idea per caption, max 4 words, centre screen, high contrast.
- New caption every 1.5 seconds, exactly on the beat of the spoken word.
- Highlight the single keyword in yellow; everything else white.
- Never caption filler words ("um", "so", "basically") — cut them instead.
- Burn captions in; never rely on the platform's auto-captions.

3. RETENTION MECHANICS
- Pattern interrupt every 5 seconds: zoom cut, B-roll, or on-screen text pop.
- The 8-second check: restate the payoff ("by the end you'll have [result]").
- Loop the ending into the opening line so replays feel seamless.
- One call to action only, in the last 2 seconds: "follow for part 2".
- Post, then reply to the first three comments within 30 minutes — and pin
  the comment that asks the question your next Short answers.
"""

def assemble_shorts_playbook():
    """Return the playbook text exactly as stored, no decoration added."""
    return SHORTS_PLAYBOOK

def main():
    sys.stdout.write(assemble_shorts_playbook())

if __name__ == "__main__":
    main()
