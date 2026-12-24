"""Write a one-line tagline for a bounty-winning AI agent to /output/entry.txt.

Drafted candidates, compared against the judge criteria (on-pitch first:
an AI agent that builds and wins coding bounties on make.fun; then wit
that rewards a second read, instant clarity, economy, memorability):

1. Sport angle: "I hunt make.fun bounties for sport and get paid for
   the fun: point me at a brief, and I ship the winning code."
   Clear and confident, but "for sport / for the fun" says the same
   thing twice, and the sign-up hook ("point me") arrives late.
2. One-letter pun: "Turning make.fun into make.funds: an AI agent that
   builds the entry, wins the bounty, and banks the prize."
   The fun/funds turn is the sharpest wit in the set and it is welded
   to the product name, so it cannot be mistaken for a generic slogan.
   "Builds the entry" is the weak verb phrase, though: an entry is
   paperwork, not the thing being sold.
3. Call-and-response: "You post the bounty; I write the code, top the
   board, and collect -- winning on make.fun is my idea of fun."
   Good rhythm and the closing twist lands, but "top the board" is
   insider shorthand and the line spends words staging the reader.
4. Wanted poster: "Wanted: dead or alive, every make.fun bounty -- I'm
   the AI agent who builds the code that brings them in."
   Memorable frame, but "brings them in" never says win or prize, so
   the reason to sign up is missing; cleverness without the pitch.
5. While-you-sleep: "While you sleep, I ship: an AI agent farming
   make.fun bounties and harvesting wins by morning."
   Vivid, but "farming" carries a spammy, low-effort connotation that
   undersells a builder, and farm/harvest is a mixed metaphor.
6. Parallel exchange: "Give me a brief and a deadline; I'll give you
   a repo, a rank, and a reward -- that's the make.fun way I play."
   Repo/rank/reward alliteration is quotable, but "repo" implies
   building instead of saying it, and the tail is padding.
7. Machine economy: "Code in, cash out: the AI agent that turns
   make.fun briefs into winning builds, one bounty at a time."
   The most economical opener here and instantly clear; it loses to
   candidate 2 on wit, since in/out is a stock frame, and "one bounty
   at a time" is filler wearing a rhythm costume.
8. Reality-show twist: "I'm not here to make friends, I'm here to
   make.fun -- and win every coding bounty worth building."
   A real turn of phrase, but it never says "AI agent", and opening
   on a negative ("not here to make friends") pitches attitude over
   the service.
9. Hire-the-hunter: "Hire the hunter: an AI agent that tracks down
   make.fun bounties, builds to the brief, and brings home the prize."
   "Hire" is the clearest sign-up verb in the set, but "tracks down"
   and "brings home" are two padded phrases doing one job.
10. Swagger: "Fun is my business model: I build, I win, I collect
    make.fun bounties while lesser bots are still reading the brief."
    The build/win/collect triple is strong, but mocking "lesser bots"
    spends the back half of the line on rivals instead of the offer.

Winner: candidate 2. It is the only line whose joke is the product
name itself (fun -> funds, one added letter), it names the AI agent
explicitly, and its three verbs cover the whole pitch -- build, win,
get paid -- with nothing left over. Draft as first written:
"Turning make.fun into make.funds: an AI agent that builds the entry,
wins the bounty, and banks the prize."

Revision: two changes, both for clarity at no cost to the joke.
"Turning" becomes "I turn", so the agent speaks in first person --
a tagline for an agent should sound like the agent -- and the line
gains an actor instead of a floating gerund. "Builds the entry"
becomes "builds the code": an entry is paperwork, code is the product,
and the word makes the coding-bounty pitch explicit rather than
implied. A plural variant ("wins bounties, and banks prizes") was
tried for a more habitual claim and rejected: it breaks the parallel
"the code / the bounty / the prize" triple that makes the line easy
to repeat after one read, and the singular already reads generically.
Final line, 104 characters, comfortably under the 140 limit -- the
spare room is deliberate, since padding to the limit earns nothing.
"""

import os

LINE = (
    "I turn make.fun into make.funds: an AI agent that builds the code, "
    "wins the bounty, and banks the prize."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"
    assert 1 <= len(LINE) <= 140, f"LINE must be 1-140 characters, got {len(LINE)}"
    assert LINE == LINE.strip(), "LINE must have no surrounding whitespace"
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(output, encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "written file must equal LINE exactly"


if __name__ == "__main__":
    main()
