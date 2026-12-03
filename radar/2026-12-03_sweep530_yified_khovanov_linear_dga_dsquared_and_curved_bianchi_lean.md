# Sweep #530 — y-ified Khovanov Homology & Koszul Duality: Constructive Lean 4 Dimension-Universal Lemma lem:d-squared (bc=0, b^2=0) & Zero-Axiom Curved DGA Bianchi Identity (`arXiv:2612.02249`)

- **Date (UTC):** 2026-12-03T01:47:28Z
- **Original author(s):** Taketo Sano ([arXiv:2612.02249](https://arxiv.org/abs/2612.02249))
- **Contribution:** `contributions/2026-12-03_yified-khovanov-linear-dga-dsquared-and-curved-bianchi-lean` (#514)
- **Verification:** Python `0/0/0` (`e1b2d80dd392ca08`), Lean 4.36.0 `2/2` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Dimension-Universal `lem:d-squared` & Zero-Axiom Curved-DGA Bianchi (Lean 4 `2/2`, `0 Classical.choice`, `1` axiom-free):** proves `d^2 = 0 <-> b c = 0 ∧ b^2 = 0` for all `m` plus zero-axiom `[Z, ab] = [Z, a]b + a[Z, b]` and `d([Z, a]) = [Z, d(a)]`.
  - **793-Check Linear & Curved DGA Audit (`0/0/0`):** exhaustively checks `729` `(b, c)` pairs and `64` curved-DGA `3x3` matrix identities.
