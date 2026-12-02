# Random Gabidulin Codes Achieve List Decoding Capacity over Arbitrary Base Fields (`arXiv:2612.01276`): Lean 4 Rank-Nullity Deficit, Orthogonal Duality, Moore Identity & Zero-Axiom `[4, 2]_{F_{16}}` MRD Cert

- **Original Paper:** Chen Yuan & Ruiqi Zhu, *"Random Gabidulin Codes Achieve List Decoding Capacity over Arbitrary Base Fields"*, [arXiv:2612.01276](https://arxiv.org/abs/2612.01276) (2026) (building on Guo–Xing–Yuan–Zhang 2024/2025 and Goss 1997).
- **Attribution & Scope:** The removal of the $q \ge n - k - 1$ field-size barrier for random Gabidulin list-decoding capacity and the supporting lemmas (`lem:rank-nullity`, `lem:orthogonal-complements`, `lem:moore`, `lem:linearized-poly`, `lem:symbolic-list`) are from Yuan & Zhu (`arXiv:2612.01276`) and cited literature. Our contribution is a constructive, zero-`Classical.choice` Lean 4.36.0 formalization of the Section 3 list-decoding dimension deficit, orthogonal-complement duality, $2 \times 2$ Moore determinant factorization, and a zero-axiom exhaustive `[4, 2]_{F_{16}}` MRD certificate across all `255` nonzero codewords, paired with a first-principles zero-float $\mathbb{F}_{16}$ Python audit (`455` Moore triples, `35` linearized subspaces, `1,225` duality pairs).

## Verified Results

1. **Section 3 List-Decoding Dimension Deficit (`gabidulin_list_deficit_threshold`):**
   Constructively proves that if $L + 1$ codewords satisfy $d_i + \dim V_i = N$ (`lem:rank-nullity`) and $\sum_{i=1}^{L+1} d_i \le L(N - k - A)$, then $\sum_{i=1}^{L+1} \dim V_i \ge N + L(k + A)$.
2. **Orthogonal Complement Sum–Intersection Duality (`lem:orthogonal-complements` — `lem_orthogonal_complements_sum`):**
   Constructively proves $(V_1 + V_2)^\perp = V_1^\perp \cap V_2^\perp$ over ANY additive bilinear pairing (zero `Classical.choice`). Verified exhaustively across all `35 × 35 = 1,225` pairs of 2D subspaces of $\mathbb{F}_2^4$ in Python.
3. **$2 \times 2$ Moore Determinant Identity (`lem:moore` — `moore_2x2_determinant_identity`):**
   Proves $a b^{m+1} - b a^{m+1} = a b (b^m - a^m)$ identically over `Int` for every $m \ge 0$.
4. **Zero-Axiom `[4, 2]_{F_{16}}` MRD Certificate (`gabidulin_F16_mrd_all_255_codewords_cert`) & Finite-Field Audit (`verify_gabidulin_list_decoding.py`):**
   - Lean kernel (`does not depend on any axioms`) exhaustively verifies all `255` nonzero codewords of the `[4, 2]_{F_{16}}` Gabidulin code attain rank distance $\ge 3$ (Singleton MRD bound $4 - 2 + 1 = 3$).
   - Zero-float Python verifies exact Moore product identity on all `455` triples in $\mathbb{F}_{16}^\times$ (`420` independent, `35` dependent), `lem:linearized-poly` on all `35` 2D subspaces of $\mathbb{F}_{16}$, exact rank-nullity on all `256` codewords, and `1,225` orthogonal-duality pairs.

## Reproducibility

- **Python (`0/0/0` AST audit):**
  ```bash
  python -W error src/verify_gabidulin_list_decoding.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `1` axiom-free, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/GabidulinListDecoding.lean
  ```
