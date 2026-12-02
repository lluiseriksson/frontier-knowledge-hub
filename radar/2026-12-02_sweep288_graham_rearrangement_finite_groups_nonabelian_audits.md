# Sweep #288 — Graham's Rearrangement Conjecture in Finite Groups: Universal Core & Non-Abelian Group Audits (`arXiv:2612.02209`)

- **Date (UTC):** 2026-12-02T09:28:58Z
- **Original authors:** Peiru Kuang & Yan Wang ([arXiv:2612.02209](https://arxiv.org/abs/2612.02209))
- **Contribution:** `contributions/2026-12-02_graham-rearrangement-finite-groups-nonabelian-audits-and-lll-exposure-core` (#268)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 8c53fc21d5a11fbb`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `2` axiom-free):**
  - Universal Lean proofs over abstract groups (`GroupOps G`) of interval-product collision equivalence & rainbow-path translation, falling-factorial exposure bounds (`lem:ordered-color-exposure`), cleared Weierstrass/LLL product step (`eq:permutation-lll`), and walk-measure lower bound $\theta\ge\mu/4$.
  - Exhaustive 100% (`285/285`) non-abelian Graham rearrangeability certification on $S_3$ (`31/31`), $D_4$ (`127/127`), $Q_8$ (`127/127`) + full-size $A_4$ (`n=11`), Cayley double-counting, random-walk $p_t$, and exact Lemma `2.1(iii)` collision expectations.
