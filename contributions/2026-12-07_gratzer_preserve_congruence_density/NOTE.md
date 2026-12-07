# Which finite lattice extensions preserve congruence density? (arXiv:2612.07935)

- **Author:** George Grätzer (`math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_gratzer_preserve_congruence_density.py](verify_gratzer_preserve_congruence_density.py) — `8/8` exhaustive sublattice, principal-congruence closure, and `Fraction` density checks pass (`CERT_SHA256=7b92f9c09201df0fb3d7608d41b386c2048677e7042c18303bfe607d5b23163c`).
  - Verifies Figure 1 opening dichotomy (`B_2 + top` preserves `cd=1/2` with $8$ congruences vs subdivided edge `N_5` drops to `5/16`).
  - Exhaustively checks ALL sublattices $S \subseteq L$ across $B_2 \dot{+} B_2$, $C_1 + B_2 + C_1$, $N_5$, $M_3$, and $B_2 + C_2$, verifying both Grätzer's Main Theorem iff characterization ($\operatorname{cd}(L)=\operatorname{cd}(S) \iff$ every $u \in L \setminus S$ is comparable to all of $L$) and `cor:intermediate` (exactly $2^r$ intermediate sublattices $S \cup U$ with $|\operatorname{Con}(S \cup U)| = 2^{|U|} |\operatorname{Con} S|$).
- **Lean 4.36.0 kernel:** [GratzerPreserveCongruenceDensity.lean](lean/GratzerPreserveCongruenceDensity.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
