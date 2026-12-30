"""One Channel: does thinking beat habit? Two lost hikers, one radio, 300 seconds until first light."""
import random
import sys

# reports needed from each hiker, gusts on or off, how fast each hiker loses nerve when alone
DRAFTS = {1: (8, False, (1, 1)), 2: (8, True, (1, 1)), 3: (10, True, (1, 1)), 4: (10, True, (0.6, 1.3))}

# A gust hits the hiker you cannot hear. Go to them now?
# into = seconds into the current report, ended = a report has just ended, steady = they cope well alone
BOTS = {
    "timer":         None,  # changes hiker every 14 seconds, whatever happens
    "always finish": lambda into, ended, steady: ended,
    "always go":     lambda into, ended, steady: True,
    "one clue":      lambda into, ended, steady: into <= 4,
    "two clues":     lambda into, ended, steady: into <= (0 if steady else 4),
}

def both_found(draft, bot, seed):
    need, gusts, temper = DRAFTS[draft]
    rng, nerve, reports, left_at = random.Random(seed), [100, 100], [0, 0], [0, 0]
    on = into = blowing = 0
    for t in range(300):
        if gusts and not blowing and rng.random() < 1 / 25:
            target, blowing, force = rng.randrange(2), 8, rng.choice((2, 8))  # the player never sees the force
        other = 1 - on
        ended = into == 0 and t - left_at[other] >= 12
        if bot == "timer":
            go = t % 14 == 13
        elif blowing and target == other:
            go = BOTS[bot](into, ended, temper[other] < 1)
        else:
            go = ended and not blowing  # nobody leaves a hiker in the middle of a gust
        if go:
            left_at[on], on, into = t, other, 0  # an unfinished report is lost
        else:
            into += 1
            if into == 12:
                reports[on], into = reports[on] + 1, 0
        for h in (0, 1):
            if h == on:
                nerve[h] = min(100, nerve[h] + 2)
            else:
                nerve[h] -= temper[h] * (1 + (force if blowing and target == h else 0))
            if nerve[h] <= 0:
                nerve[h], reports[h] = 50, 0  # they walk, and you start again
        blowing = max(0, blowing - 1)
    return min(reports) >= need

if __name__ == "__main__":
    nights = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    if not 1 <= nights <= 100000:
        raise SystemExit("Choose 1 to 100000 nights")
    for draft in map(int, sys.argv[2:] or DRAFTS):
        print("draft", draft, {bot: round(100 * sum(both_found(draft, bot, s) for s in range(nights)) / nights) for bot in BOTS})
