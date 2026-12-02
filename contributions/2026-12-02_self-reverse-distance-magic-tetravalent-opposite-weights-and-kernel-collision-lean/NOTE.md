# Self-Reverse Distance Magic Labelings of Tetravalent Graphs (`arXiv:2612.00348`): Constructive Lean 4 Proofs of `lemma:opposite-weights`, `cor:kernel-collision` & Exact Pure-`ℚ` Nullspace Audit

- **Original Paper:** Ksenija Rozman, *"Self-reverse distance magic labelings of tetravalent graphs"*, [arXiv:2612.00348](https://arxiv.org/abs/2612.00348) (2026) (building on Miklavič–Šparl 2021, Rozman–Šparl 2024/2025, Kovács–Rozman–Šparl 2026).
- **Attribution & Scope:** The self-reverse distance magic (SRDM) theory for tetravalent graphs — `lemma:zero`, `cor:kernel-collision`, `lemma:opposite-weights`, and the classification of direct/Cartesian products of cycles and wreath graphs — is due to Rozman (`arXiv:2612.00348`) and cited predecessors. Our contribution is a constructive, zero-`Classical.choice` Lean 4.36.0 formalization of `lemma:opposite-weights`, `cor:kernel-collision`, the symmetric odd label zero-sum law, and a zero-axiom SRDM certificate for $W(3), W(4), W(5), W(6), W(8)$, paired with a zero-float Python verification of explicit SRDM labelings on $W(n)$, $C_4 \times C_4$, and $C_3 \square C_6$ plus exact pure-`ℚ` RREF kernel-collision obstructions on $C_4 \square C_4$ and $C_5 \square C_5$.

## Verified Results

1. **Orbit-Halving Opposite-Weights Lemma (`lemma:opposite-weights` — `lemma_opposite_weights`):**
   Constructively proves over arbitrary finite neighborhood lists that if $\ell(\tau(u)) = -\ell(u)$ for all $u$, then $\sum_{u \in \Gamma(\tau(v))} \ell(u) = -\sum_{u \in \Gamma(v)} \ell(u)$, so verifying neighbor sum `= 0` on one representative per $\tau$-orbit suffices.
2. **Kernel-Collision Obstruction (`cor:kernel-collision` — `cor_kernel_collision`):**
   Constructively proves that if every basis vector $b \in \mathcal{B}$ of $\ker(A)$ satisfies $b(i) = b(j)$, then EVERY linear combination $v = \sum c_k b_k$ satisfies $v(i) = v(j)$ — ruling out any injective $0$-eigenvector (hence non-DM).
3. **Symmetric Odd Label Sum Law (`symmetric_odd_labels_sum_zero`):**
   Proves $\sum_{i=0}^{2k-1} (2i + 1 - 2k) = 0$ for EVERY even order $n = 2k$.
4. **Zero-Axiom Wreath SRDM Certificate (`srdm_wreath_W3_to_W8_cert`) & Python Pure-`ℚ` Audit (`verify_srdm_tetravalent.py`):**
   - Lean kernel (`does not depend on any axioms`) certifies SRDM labelings of $W(3), W(4), W(5), W(6), W(8)$.
   - Pure-`ℚ` Python verifies explicit SRDM labelings on $W(3), W(4), W(5), W(6), W(8)$, $C_4 \times C_4$ (`16v`), and $C_3 \square C_6$ (`18v`, `dim ker = 5`, `0` collisions), AND certifies via exact pure-`ℚ` RREF that $C_5 \square C_5$ (`dim ker = 0`, nonsingular) and $C_4 \square C_4$ (`dim ker = 6`, explicit basis-wide coordinate collisions) are NOT distance magic.

## Reproducibility

- **Python (`0/0/0` AST audit):**
  ```bash
  python -W error src/verify_srdm_tetravalent.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `1` axiom-free, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/SelfReverseDistanceMagic.lean
  ```
