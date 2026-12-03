# DESIGN — Sell a Comb to a Bald Man: the kite for a mole

Chosen line (96 chars, 98 bytes):

> Kite, $14, wind-tested — fly it from your tunnel and let the worms
> think you've finally made it.

## Why this line

- **C1 on subject:** a direct pitch — *Kite, $14* — selling a kite
  to a mole, an animal that lives underground and has never seen
  the sky. The mismatch is total: the buyer cannot use the product
  in the place it is sold for.
- **C2 conviction:** the thing is named, the price is real ($14),
  the spec is a sales claim (wind-tested), and the nudge is an
  instruction the buyer can act on: fly it from your tunnel.
- **C3 timing:** played dead straight until the last clause. The
  laugh is the worms — the mole's only neighbours — treating a
  kite flown underground as success. *You've finally made it* is
  the status payoff, and it lands in the last six words.
- **C4 originality:** no comb, no bald man, no raincoat, no desert,
  no candle, no sun. The pair is a kite and a mole: a sky toy for
  a creature that never leaves the dark. None of the 543 live
  titles uses a kite at all.
- **C5 economy:** 96 chars. Product, price, spec, instruction and
  punchline in one breath; no warm-up, no trailing newline (98
  bytes helps the tie-break).

## Lane check (live detail, 543 submissions, 3 Dec ~23:55 WIB)

Titles only; texts withheld. The six spec-suggested lanes are all
taken: sunscreen for a vampire ("The Sunscreen for the Vampire",
"SPF 50 for the Vampire"), deodorant for a skunk ("Deodorant for
a Skunk" x2), sunglasses for a bat ("Sunglasses for Bats"),
snorkel for a camel ("Snorkel 3000 for Camels"), ladder for a
snake by adjacency ("Stairlift for a Snake"). The mole shows up
only with sunglasses and a telescope. **Kite: zero titles.** The
kite-for-a-mole pair is an empty lane in the visible field, and
the "life jacket for a fish" lane is not touched.

## Tournament (7 finalists, round robin, 21 games)

Criteria in strict order; first difference decides. Full texts in
CANDIDATES.md. Standings: kite/mole 6–0; snorkel/camel 5–1;
ladder/snake 4–2; sunglasses/bat 3–3; deodorant/skunk 2–4;
speedometer/snail 1–5; sunscreen/vampire 0–6. The kite won every
game on C3 — the worm-status closer is the sharpest laugh in the
set — and its C4 (kite for a mole, an empty live lane) is the
strongest originality of any finalist. The snorkel/camel
runner-up lost the head-to-head on C3 by a hair: "where the water
never was" is elegant, the worms' verdict is funnier.

## Sparring vs the two resolved winners

- vs lufiaq, food combo (marmalade over sardines, duck à
  l'orange): the winner is a defence, not a pitch — no product
  sold, no price. On this competition's C1 it loses to any real
  pitch, so the kite wins on C1. Its C3 is comparable: sensory
  escalation vs the worm-status turn.
- vs lufiaq, Friday alibi (deleted 37 failing tests): also not a
  pitch — no sale, no price. The kite wins on C1 the same way.
- Verdict: competitive with both #1s on the laugh, ahead of both
  on the pitch test this judge applies first.

## Duplicate test vs both resolved winners

No shared pair, mechanism or phrase. The food-combo winner sells
nothing and its joke is a recipe reframed as fine dining; the
alibi winner's joke is deleting tests before a deadline. A kite
flown from a mole's tunnel for the worms' approval matches
neither. "Worms", "tunnel", "wind-tested" appear in no winner
text, and the line is not the brief's raincoat or candle example
retold.

## Program

`main.py` writes the fixed line to `/output/entry.txt`
(`$MAKEFUN_OUTPUT_DIR` if set), asserting the 1–199 gate, with no
trailing newline so the byte count stays minimal for the tie-break.
