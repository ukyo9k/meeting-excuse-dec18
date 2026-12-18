"""The funniest excuse for missing a meeting: drafting notes.

Brief: one English sentence, at most 20 words, 1-150 characters, that an
employee could actually say to their boss after completely forgetting an
important meeting. Humor first, then originality, then natural delivery.
No dog-ate-my-homework, no traffic, no preamble.

Candidates drafted in this session:

1.  "I saw the invite, nodded at it like we'd agreed, and my calendar
    took that as a no."
    Clever personification, but the laugh needs a beat of decoding and
    "took that as a no" is a little abstract spoken aloud.
2.  "My reminder fired, and I snoozed it with such confidence that I
    believed past-me had handled it."
    Relatable, but snooze/past-me is a well-worn mechanism in a big field.
3.  "I was there in spirit, which unfortunately doesn't show up on Zoom."
    Short and sayable, yet "in spirit" is a stock phrase doing the work.
4.  "I prepared so hard I attended the rehearsal in my head and skipped
    the premiere."
    Nice rehearsal/premiere contrast; slightly writerly for a boss's door.
5.  "I mistook the invite for a suggestion, and my brain politely
    declined on my behalf."
    Good bureaucratic absurdity, but two soft jokes instead of one punch.
6.  "I set three alarms, then negotiated with all three like they
    worked for me."
    Vivid and very sayable; alarm-negotiation is a familiar comic beat.
7.  "I remembered at 3:07, exactly when remembering stopped being useful."
    Dry and true, but it confesses plain forgetting with only a wry tail.
8.  "My calendar said tentative, so I tentatively forgot with complete
    commitment."
    The tentative/commitment flip is neat; "tentatively forgot" stumbles
    a little in the mouth.
9.  "I joined the wrong meeting, nodded for twenty minutes, and left
    feeling productive."
    A concrete scene with a self-own at the end. Strong, but "feeling
    productive" is the speaker grading themselves, which is softer than
    somebody else delivering the verdict.
10. "I thought 'see you there' was a figure of speech, so I took it
    figuratively."
    Tidy wordplay, but it reads written rather than spoken, and it makes
    the speaker sound pleased with the excuse instead of caught out.

Why the winner wins: it keeps candidate 9's concrete, instantly pictured
scene -- the wrong room, full confidence -- and replaces the soft ending
with other people ratifying the mistake. Being thanked for input you
never meant to give is the twist: the employee was not absent, they were
successfully present in the wrong place, which is funnier and fresher
than forgetting, alarms, traffic, or pets. It also sounds like something
a real person blurts out, it needs no setup, and the punchline lands on
the final word.

Revision pass (wording actually changed):
- Draft: "I accidentally joined the wrong meeting, nodded along for
  twenty minutes, and left feeling weirdly productive."
- Cut "accidentally" (the wrong meeting already says it) and the nodding
  detail (scene-setting the punchline does not need).
- Merged in candidate 9's scene with a new ending: instead of the
  speaker feeling productive, the strangers thank them, so the last
  beat is external proof of the blunder.
- "attended" replaced "joined" because it sounds like a formal report
  to a boss, which makes the confession funnier; "so convincingly that"
  sets up a consequence the listener does not predict.
- Added "valuable" before "input": one extra word of unearned praise
  that sharpens the absurdity without slowing delivery.
- Final check aloud: one breath, one sentence, no preamble, and the
  laugh sits on "valuable input" at the very end.
"""

import os
import sys

LINE = (
    "I attended the wrong meeting so convincingly "
    "that they thanked me for my valuable input."
)


def self_check(line: str) -> None:
    if not 1 <= len(line) <= 150:
        raise ValueError(f"line must be 1-150 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    words = line.split()
    if len(words) > 20:
        raise ValueError(f"line must be at most 20 words, got {len(words)}")
    terminators = sum(line.count(mark) for mark in ".!?")
    if terminators != 1 or line[-1] not in ".!?":
        raise ValueError("line must be exactly one sentence")


def main() -> int:
    self_check(LINE)

    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    written = None
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            written = path
            break
        except OSError as error:  # fall back to ./output/entry.txt
            last_error = error
    if written is None:
        print(f"could not write entry: {last_error}", file=sys.stderr)
        return 1

    with open(written, encoding="utf-8") as handle:
        readback = handle.read().rstrip("\n")
    if readback != LINE:
        print("readback mismatch", file=sys.stderr)
        return 1

    print(LINE)
    print(f"characters: {len(LINE)}")
    print(f"words: {len(LINE.split())}")
    print(f"written: {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
