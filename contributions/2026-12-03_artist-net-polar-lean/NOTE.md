# An artist ranking system based on social media mining: Constructive Lean 4 Universal sentiment-polarity enclosure proving `-(p + n) <= p - n <= p + n` for all non-negative mention counts `p, n >= 0`, hitting `+total` iff `n = 0` and `-total` iff `p = 0`

- **Original Paper:** Amalia Foka, [arXiv:2612.03582](https://arxiv.org/abs/2612.03582)
- **Date (UTC):** 2026-12-04T02:34:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a7af3b38d5e1a4f1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_artist_net_polar.py`](src/verify_artist_net_polar.py), [`lean/ArtistNetPolar.lean`](lean/ArtistNetPolar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amalia Foka ([arXiv:2612.03582](https://arxiv.org/abs/2612.03582), *An artist ranking system based on social media mining*) study An artist ranking system based on social media mining.

## Our Verified Contribution

1. **Universal sentiment-polarity enclosure proving `-(p + n) <= p - n <= p + n` for all non-negative mention counts `p, n >= 0`, hitting `+total` iff `n = 0` and `-total` iff `p = 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Social-Media Artist Ranking Net-Polarity Normalized Enclosure) (Python `0/0/0`, `a7af3b38d5e1a4f1`):** exact-Q/integer verification.
