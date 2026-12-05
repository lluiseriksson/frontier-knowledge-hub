# Investigating the highly ionized gas in UM 461: a reionization era analog: Constructive Lean 4 Universal O32 Ionization Partition proving total forbidden oxygen emission `tot = o3 + o2` combining doubly-ionized [O III] `o3` and singly-ionized [O II] `1 <= o2` satisfies `o3 < tot` and `tot - o3 = o2`.

- **Original Paper:** Oskar Aranguré, Nimisha Kumari, Claus Leitherer et al., [arXiv:2611.38199](https://arxiv.org/abs/2611.38199)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`db761a859453148a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_um461_hion_g.py`](src/verify_um461_hion_g.py), [`lean/Um461HionG.lean`](lean/Um461HionG.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Oskar Aranguré, Nimisha Kumari, Claus Leitherer et al. ([arXiv:2611.38199](https://arxiv.org/abs/2611.38199), *Investigating the highly ionized gas in UM 461: a reionization era analog*) study Investigating the highly ionized gas in UM 461: a reionization era analog.

## Our Verified Contribution

1. **Universal O32 Ionization Partition proving total forbidden oxygen emission `tot = o3 + o2` combining doubly-ionized [O III] `o3` and singly-ionized [O II] `1 <= o2` satisfies `o3 < tot` and `tot - o3 = o2`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UM 461 Reionization-Analog High-vs-Low Ionization Oxygen-Flux Conservation) (Python `0/0/0`, `db761a859453148a`):** exact-Q/integer verification.
