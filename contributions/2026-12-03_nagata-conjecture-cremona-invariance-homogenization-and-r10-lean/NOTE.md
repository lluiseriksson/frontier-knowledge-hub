# Nagata's Conjecture: Constructive Lean 4 Quadratic Cremona Invariance (C^2, -K.C), Cyclic Homogenization (Lem.2.1), r=9 Sharpness & 2-Adic Descent for r=10

- **Original Paper:** Thomas Eckl, [arXiv:2612.02169](https://arxiv.org/abs/2612.02169)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e080e8cef1d4a92e`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_nagata_cremona_homogenization.py`](src/verify_nagata_cremona_homogenization.py), [`lean/NagataCremonaHomogenization.lean`](lean/NagataCremonaHomogenization.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Thomas Eckl ([arXiv:2612.02169](https://arxiv.org/abs/2612.02169), *Nagata's Conjecture: Proof and Formalization by Open AI*) presents a self-contained proof of Nagata's conjecture (`Nagata-proper-thm`: for `r >= 10` very general points in `P^2`, `|dL; m_1 p_1, ..., m_r p_r|` is empty when `d sqrt(r) <= sum m_i`), using cyclic-permutation homogenization (`Lem.2.1`: `A_{d, m} = U_r -> A_{r d, sum m_i, r} = U_r`) and Picard-group arithmetic on `Bl_r P^2`.

## Our Verified Contribution

1. **Quadratic Cremona Invariance, Cyclic Homogenization (`Lem.2.1`) & Strict `r = 10` Descent (Lean 4):** Proves constructively (`0 Classical.choice`, `3/3` theorems): (a) the standard quadratic Cremona involution `(d; m_1, m_2, m_3) -> (2d - s; d - m_2 - m_3, d - m_1 - m_3, d - m_1 - m_2)` preserves BOTH self-intersection `C^2 = d^2 - m_1^2 - m_2^2 - m_3^2` AND canonical degree `-K_X . C = 3d - m_1 - m_2 - m_3` and satisfies `cremona^2 = id`; (b) exact cyclic-homogenization equivalence `r d^2 <= M^2 <-> r (r d)^2 <= (r M)^2` plus `r = 9` exact boundary sharpness `9 (3m)^2 = (9m)^2`; AND (c) constructive 2-adic descent proving `10 d^2 != M^2` for ALL `d >= 1` (strict gap at `r = 10`)!
2. **6,553-Check Cremona & Homogenization Audit (Python `0/0/0`):** Audits `625` Cremona tuples, `5,928` homogenization equivalences (`r = 9..16`), `r = 9` sharpness, and `r = 10` non-squareness.
