# Running a studio session

Pick one player question. Use the [core brief](studio/core-brief.md) if the answer would change what you build. Give the maker [the goal and constraints](studio/intent-and-summary-packet.md) and let them choose the method. Bring in the [observer](agents/observer.md) for a fresh read. Save only what changes the next decision.

## Start small

1. Copy [the project card](studio/project.yaml) to a private folder for the experiment. It is a worksheet. The board owns current status.
2. Rank the next playable experiment on the board. When you are unsure what to try, start with [dependencies](studio/dependency-stack.md) or [take a small paper prototype for a spin](examples/crossing.md).
3. The maker tests a pinned candidate, records the build and check, and hands the goal to an independent observer. Use the [anonymous ledger](studio/playtest-ledger.md). If a player asks for an arrow, record the request and the moment they hesitated. Compare an arrow against a lighting change before concluding what they needed.
4. The owner records a decision. Keep preserves the idea for integration. Recheck the actual merged build before calling it delivered.

## Specialists by question

Each profile is a prompt you may consult. Use the three basic guides first. No agent runs automatically.

- [experience-director](.claude/agents/experience-director.md) — Draft a player outcome and stop condition for the owner to decide.
- [elegance-systems-architect](.claude/agents/elegance-systems-architect.md) — Find rules whose removal might preserve the experience.
- [decision-balance-theorist](.claude/agents/decision-balance-theorist.md) — Check risky choices for dominant strategies and hidden information.
- [narrative-world-weaver](.claude/agents/narrative-world-weaver.md) — Connect the world fiction to a readable consequence.
- [ux-feel-engineer](.claude/agents/ux-feel-engineer.md) — Trace input, timing and accessibility for a playable action.
- [graybox-prototyper](.claude/agents/graybox-prototyper.md) — Build a minimal, reversible experiment.
- [playtest-metrics-researcher](.claude/agents/playtest-metrics-researcher.md) — Interpret a real play session independently of the maker.
- [market-value-strategist](.claude/agents/market-value-strategist.md) — Decide whether a costly extension serves a specific audience.

## Diagnostic prompts

These are optional Markdown prompts for a compatible agent client. Read the linked procedure directly in any other tool. The slash commands ask for analysis only.

| Procedure | Commands |
|---|---|
| [Find the smallest playable loop and its riskiest premise.](.claude/skills/core-and-dependency-stack/SKILL.md) | [/core-cut](.claude/commands/core-cut.md), [/dependency-stack](.claude/commands/dependency-stack.md) |
| [Investigate feature complexity and duplicated rules.](.claude/skills/elegance-smell-audit/SKILL.md) | [/elegance-smell](.claude/commands/elegance-smell.md) |
| [Review the information and time available for a decision.](.claude/skills/decision-flow-and-info-balance/SKILL.md) | [/flow-decision-audit](.claude/commands/flow-decision-audit.md) |
| [Check counterplay against an adapting opponent.](.claude/skills/balance-game-theory-yomi/SKILL.md) | [/yomi-balance](.claude/commands/yomi-balance.md), [/nigel-11](.claude/commands/nigel-11.md) |
| [Find incentives that compete with the intended play.](.claude/skills/motivation-and-reward-alignment/SKILL.md) | [/reward-align](.claude/commands/reward-align.md) |
| [Test whether fiction teaches mechanics through consequences.](.claude/skills/narrative-integration/SKILL.md) | [/narrative-integrate](.claude/commands/narrative-integrate.md) |
| [Isolate controls and feedback in a rough playable build.](.claude/skills/interaction-feel/SKILL.md) | [/feel-ux-pass](.claude/commands/feel-ux-pass.md), [/graybox-loop](.claude/commands/graybox-loop.md) |
| [Separate evidence from explanations after an uncoached playtest.](.claude/skills/playtest-interpretation/SKILL.md) | [/playtest-decode](.claude/commands/playtest-decode.md) |
| [Select between costly competing features under uncertainty.](.claude/skills/scope-and-value/SKILL.md) | [/value-curve](.claude/commands/value-curve.md), [/complex-tradeoff](.claude/commands/complex-tradeoff.md) |

## Check evidence

Try the sample first. Both sample files describe a fictional run.

```sh
python verify.py examples/candidate.json examples/receipt.json --brief studio/core-brief.md --changed ./assets/cart.png
```

For real work use `python studio.py candidate ID` to export the current reviewed record as JSON. Give the checker a separate result from the actual build and review system. Use the same ID, attempt, build and exact source revision. Use `--changed` with project-relative changed paths and `--brief` with the current brief. A zero exit means the supplied records agree. The inputs and names are self-reported. This tool cannot authenticate reviewers, establish CI provenance, discover omitted paths or grant release approval.

The check reports mismatches, failed builds, missing observations or review separation, final art before a kept prototype and briefs exceeding a configurable byte budget. The sample budget is 40 KiB. Reduce it or change it with `--budget` to suit the project. These checks are opt-in. No shell or editor hooks are installed.

## Optional craft notes

Use [world vocabulary](studio/metaphor-vocabulary.md) to check that cues match consequences. Keep [input timing](studio/control-feel-spec.md) specific to each device. Record an explicit reason for its response target. Consult [scope versus value](studio/value-curve.md) and [tradeoffs](studio/tradeoff.md) when an expensive idea competes with a proven change. Park the rest in [Later](studio/liquid-backlog.md).
