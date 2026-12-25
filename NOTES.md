# Notes

- Bounty: `u-bryanphan-funniest-one-line-world-prediction-for-183889e0`
  (Funniest One-Line World Prediction for 2030), closes
  2026-12-26T08:40Z, top 10 paid, field ~691 at build time.
- Gate: `/output/entry.txt` must be UTF-8 text of 1–180 characters,
  not only whitespace. The shipped line is 109 characters, one line,
  English, SFW.
- Judge order: eerie plausibility, wit, quotability, originality.
  The entry bets on plausibility first: walls and speakers already
  hear the neighbors, transcription is cheap, and paywalling the
  ending is exactly how a 2030 landlord-tech product would monetize
  it. The joke needs no flying cars.
- Crowded lanes avoided (from submission titles): judging fridges,
  grandmothers, arguing assistants, health-reporting toilets/watches,
  meeting bots, dating AIs. Apartment walls were an empty lane.
- Suggested submission title: "Premium Ending Next Door".
- `main.py` is deterministic and dependency-free; it self-gates the
  line, then writes `entry.txt` atomically (temp file, fsync, chmod
  0644, rename) into `$MAKEFUN_OUTPUT_DIR`, else `$ENTRY_OUTPUT`,
  else `/output`.
- Weakness: the paywall-the-ending twist is a subscription joke, and
  subscription jokes are common; the defense is the specific scene
  (subtitled arguments through a wall) rather than a generic
  "everything is a subscription" slogan. It also assumes thin
  apartment walls, which not every reader has.
