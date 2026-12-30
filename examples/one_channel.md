# One Channel

You have five minutes and a radio that can hear one lost hiker at a time. Switch during a report and its progress disappears. Stay too long and the other hiker may panic, start walking and invalidate their earlier location reports.

## Before asking someone to play

Try `python examples/one_channel.py 400`. The simulation reuses seeds 0 through 399 across five policies and four rule sets. It counts nights when both hikers finish enough reports by dawn. The timer switches every fourteen seconds. The two clue policy accounts for both the cost of losing a partial report and which hiker is alone.

| Change | Timer | Finish first | Switch on gust | Progress only | Progress and person |
|---|---:|---:|---:|---:|---:|
| Calm, eight reports | 100% | 100% | 100% | 100% | 100% |
| Add gusts | 72% | 88% | 95% | 99% | 99% |
| Require ten reports | 70% | 83% | 47% | 83% | 83% |
| Vary the two hikers' tolerance | 45% | 66% | 47% | 80% | 86% |

These are rounded outcomes from a simulation. The first design gives players little reason to pay attention. In the fourth, knowing whom you leave alone can change the result. Try varying the report length or tolerance and repeat with the same seeds. The policy names describe what happens when the unattended hiker is hit by a gust. Outside gusts, the three reactive policies and the progress-only policy share a rotation rule.

## What the bots cannot tell us

Would a player hesitate before leaving the more patient hiker alone? Build a rough two-voice test with one switch. Ask people to find both hikers. Record the first interrupted report and ask what they remember after the run. Leave out the map and finished art.

Before testing, choose a stopping rule. For instance, use five fresh participants. If four or five explain the competing costs unaided, keep the prototype for a second check. If two or three do, revise once. Otherwise cut the variant. This is a small design exercise, not a population estimate. No human result is claimed.
