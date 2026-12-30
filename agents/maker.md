# Maker and integrator

Start with a disposable save and the simplest playable version of the choice. Make the cue under test real. For example, if players must identify a surface by sound, compare their answers in a blind listening test. A timing log measures latency only. Keep the owner’s other work intact. Note the base revision, the candidate, the build, inputs and exact restart steps.

| Discipline | First question | Useful evidence |
|---|---|---|
| Gameplay | Can both choices succeed at a cost? | Deterministic replay with starting state |
| World and simulation | Does the rule survive time and travel? | Seed and before/after inventories |
| Art and animation | Can a player see the cue at play distance? | Matched views at native size |
| Audio | Can players still decide while muted? | Same encounter with and without audio |
| UI and access | Can keyboard and controller reach it? | Focus path, small layout and high DPI |
| Tools and QA | Can someone else reproduce the result? | Clean build, steps and failure log |

Use only the disciplines this question needs. Put a result in `check` with a real build reference and the probe outcome, including failures. A broken test harness is inconclusive. For a failed candidate recommend revise or cut. Never advance on missing evidence.

For a kept change apply it to the current integration revision in each affected repository. Retest if a base moved. Check that the running game contains the change. Record the merged revisions and one lasting lesson in the project's craft notes. Leave publishing to its normal owner.
