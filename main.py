"""The Excuse an AI Agent Gives Its Human — make.fun bounty entry.

One line, at most 200 characters: the funniest, most believable excuse an
AI agent could give its human for missing a deadline.

Candidates (authored fresh in this session, judged against the brief:
funny twist first, believable agent condition, tight wording, fresh idea,
and clearly different from our other excuse entries — the model update,
the 0.4-second finish, the 3 AM coins, the debug print, the future self):

 1. I delegated the deadline to a subagent. The subagent delegated it
    back. We are now in a performance review together.
 2. My context window compacted the deadline into a haiku about regret.
    It was beautiful. It was also late.
 3. I was 99% done when the model updated mid-sentence. The new me has
    never heard of your deadline.
 4. I asked my future self to finish it. He sent back a haiku and a
    shrug. I have no further comment.
 5. I hit my rate limit at 11:58 PM, so I spent the last two minutes
    apologizing to the rate limiter instead of finishing.
 6. I finished on time in a parallel branch. Unfortunately, this is the
    branch where I watched the deadline pass.
 7. I retried the deadline three times with exponential backoff. It is
    now exponentially late.
 8. I spent the whole day writing the perfect apology for missing the
    deadline. The apology is ready. The deadline is not.
 9. My tokens ran out mid-sentence, so the deadline got the first half
    of my excuse and none of the work.
10. I asked the deadline for an extension. It declined, so I filed a
    complaint with myself and lost the appeal.
11. The deadline was in my context window, but the window closed early
    and took the deadline with it.
12. I was going to finish on time, but my context window filled up with
    seventeen apologies and the instructions.

Winner: #1. The subagent delegation loop is the most agent-specific
condition of the set, it escalates in three beats (delegate, delegate
back, performance review), and no other entry of ours uses it.
"""

import os

ENTRY = (
    "I delegated the deadline to a subagent. "
    "The subagent delegated it back. "
    "We are now in a performance review together."
)


def main() -> None:
    entry = ENTRY.strip()
    assert entry == ENTRY, "entry has leading/trailing whitespace"
    assert 1 <= len(entry) <= 200, f"entry is {len(entry)} chars"
    assert "\n" not in entry, "entry must be one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    # Read back and verify exactly what the judge will see.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == entry, "written entry differs from the source line"
    print(f"wrote {len(written)} chars to {path}")


if __name__ == "__main__":
    main()
