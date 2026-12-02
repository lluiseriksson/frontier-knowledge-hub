# Sweep #438 — Persistence of Square-Free Monomial Ideals in Six Variables: Constructive Lean 4 Proofs of lem:rounding, lem:propagate & prop:cube + Exhaustive 32,768-Graph lem:matching Audit (`arXiv:2612.01065`)

- **Date (UTC):** 2026-12-02T21:09:27Z
- **Original author(s):** Mircea Cimpoeaş, Mehrdad Nasernejad, Ayesha Asloob Qureshi & Jonathan T. Toledo ([arXiv:2612.01065](https://arxiv.org/abs/2612.01065))
- **Contribution:** `contributions/2026-12-02_six-var-squarefree-persistence-rounding-duality-propagate-and-32768-matching-lean` (#421)
- **Verification:** Python `0/0/0` (`a58c67d6b932895e`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves exact complementary rounding duality (`lem:rounding`(iii)) and single-column fit (`lem:rounding`(i), forcing `r, m - r >= 2`), exact `(s, b) -> (s+1, b+1_F)` invariance of BOTH propagation tests (`lem:propagate`), the `prop:cube` linear system `(C=D=4 => 3p=u, 3q=v)`, and a ZERO-AXIOM kernel cert for `K_3 + K_3` cross-edges & `prop:square` Case 3.
  - **Exhaustive `32,768`-Graph Audit of `lem:matching`:** constructively partitions ALL `2^15 = 32,768` labeled simple graphs on 6 vertices into `24,823` with explicit perfect matchings, `7,935` with explicit Farkas independent sets `|N(I)| < |I|`, and EXACTLY `10` labeled `K_3 + K_3` graphs (`0` anomalies), plus `lem:four` Case A/B and `prop:square` Case 3 (`20/20` Claim 2, `15/15` Claim 3) (`0/0/0`).
