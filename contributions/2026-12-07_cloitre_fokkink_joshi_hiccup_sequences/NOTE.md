# On hiccup sequences with more than two gaps (arXiv:2612.07657)

- **Authors:** Benoît Cloitre, Robbert Fokkink, Gandhar Joshi (`math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_cloitre_fokkink_joshi_hiccup_sequences.py](verify_cloitre_fokkink_joshi_hiccup_sequences.py) — `18/18` exact substitution, Zeckendorf, and recurrence checks pass (`CERT_SHA256=d672c8a50ac8518f79edb265e959108bc20d61ff0bf90fcc8f7b96491c95703e`).
  - Verifies the two-gap even-Zeckendorf hiccup recurrence `eq:zeckendorf-hiccup` (OEIS `A022342`) against greedy Zeckendorf expansions ending in $0$ and shift invariance `pro:plus1`.
  - Verifies the three-gap sequence `hic1` (`pro:1`, first 80 terms) against the Bombieri–Taylor substitution fixed point (`x->xy, y->ca, a->b, b->ca, c->cca`), verifies properties (1)–(4) over its 500-letter prefix, confirms Kimberling `A286060` deletion match `pro:2`, proves word-length recurrence $L_k = 2 L_{k-1} + L_{k-2} - L_{k-3}$ matching Pisot characteristic polynomial $t^3 - 2t^2 - t + 1$, and verifies the second three-gap sequence `hic2`.
- **Lean 4.36.0 kernel:** [CloitreFokkinkJoshiHiccupSequences.lean](lean/CloitreFokkinkJoshiHiccupSequences.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
