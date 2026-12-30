# MoshuAI GameStudio

A small game development kit for a designer and their coding agents. Put ideas in order, make one playable change and keep a record of what the player actually did.

## Try it in 30 seconds

Use Python 3.10 or newer. No services, packages, API keys or account required.

```sh
python studio.py demo
```

A courier misses a signal behind a cart. The timer works. Do you change the timing, move the signal or cut it? The demo prints a fictional rehearsal in memory and leaves your real queue untouched.

See [the studio playbook](STUDIO.md) for eight optional specialists, thirteen diagnostics, reusable worksheets and an independent evidence check.

## Run a session

Start in the root of a fresh checkout. Give your agent [AGENTS.md](AGENTS.md). Each command prints JSON so a person or a tool can read it.

```sh
python studio.py add "Paint the ferry" --later
python studio.py add "Make the crossing readable" --intent "Can a courier judge the last safe moment to cross?" --test "Revise if the cart hides the signal"
python studio.py first 2
python studio.py list
python studio.py claim maker
```

The returned ID and attempt identify this run. A claim takes the first ready item inside a single database transaction. Moving a waiting item leaves the current experiment alone. Other agents can help on that experiment. Their next claim returns idle until it is resolved.

Use [the field exercise](examples/crossing.md) to run a playtest. Substitute your real IDs and evidence below. These commands illustrate the format.

```sh
python studio.py check 2 1 maker sample-3 build-03 "Timer replay passed twice"
python studio.py observe 2 1 "The courier stopped, pointed to the lamp and waited"
python studio.py decide 2 1 keep "They predicted the closing gate"
python studio.py history
```

| Owner action | Command |
|---|---|
| Park or resume an idea | `later ID` or `ready ID` |
| Move to the front of the list | `first ID` |
| Decide after a check | `decide ID ATTEMPT keep/revise/cut "reason"` |
| Park an abandoned attempt after preserving its work | `recover ID ATTEMPT "where the patch was saved"` |

Add a retest or stopping rule with `--test`. The claim preserves that criterion in the task history. For a bare idea, agree on the test before implementing.

Prefix each command with `python studio.py`. Revise returns the idea to the queue. A new claim increments its attempt and clears the current evidence. History preserves earlier attempts. Keep requires an observation. The tool records what its users report. It cannot attest a build, conduct a human test, authenticate a worker or ship a game.

## What to copy into a game

Copy `studio.py` and the `agents/` guides, merge the working agreement into your own instructions and ignore `.studio/` in Git. Start every command from the same local working directory. The board lives in `.studio/board.sqlite`. Keep it on one machine, outside shared source and public builds. The queue is intentionally local. No daemon starts agents or submits data.

Run `python -m unittest -v` for the queue tests.

## Can a fixed habit beat the mechanic?

Run `python examples/one_channel.py 400`. In [One Channel](examples/one_channel.md), five policies try to rescue two hikers over one radio. The first version rewards every strategy equally. Changing one cost exposes the real decision before anyone has spent an evening building the art.

## Design background

Tynan Sylvester's *Designing Games* informed the questions we ask about player decisions, iteration and dependencies. His [discussion of development priorities](https://ludeon.com/forums/index.php?topic=348.0) informed the ordered list. Our own studio trials informed the claim lock, short craft guides and separate build and observation records. These are independent tools and examples.
