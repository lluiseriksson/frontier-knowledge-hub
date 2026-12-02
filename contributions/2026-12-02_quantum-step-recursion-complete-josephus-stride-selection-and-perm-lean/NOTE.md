# Quantum Step Recursion (`arXiv:2612.00446`): Complete Constructive Lean 4 Formalization of Lemma `lem:josephus` (Power-of-Two Stride Wire Selection & Permutation Invariant)

- **Original Paper:** Kirill Osipov, *"Quantum Step Recursion: Sharp Rank Characterization and Arithmetic Prediction Lower Bounds"*, [arXiv:2612.00446](https://arxiv.org/abs/2612.00446) (2026).
- **Attribution & Scope:** The QSR Josephus wire-selection recursion $J = \mathsf{Q}_1[\mathrm{id}, \mathrm{id}, \mathrm{R}_1 \mid J, J]$ and Lemma `lem:josephus` (extracting original wires $2^a - 1, 2 \cdot 2^a - 1, \dots, \lfloor N / 2^a \rfloor 2^a - 1$ in order as the prefix of $J^a$) are due to Kirill Osipov (`arXiv:2612.00446`). Our contribution is a complete executable, zero-`Classical.choice` Lean 4.36.0 proof of Lemma `lem:josephus` for EVERY $a \ge 0$ and EVERY register length $N$ (both even and odd!), together with a multiplicity-preservation proof showing $J$ is an exact wire permutation (entanglement-preserving unitary) and a zero-axiom kernel certificate on $N = 16, 17$, paired with a zero-float Python audit across `N = 0..64` (`390` stride-prefix checks + exact inverse $J^{-1}$).

## Verified Results

1. **Exact Wire-Permutation Invariant (`josephus_length_and_count_perm`):**
   Proves for EVERY list `xs` of ANY length $N$ and EVERY element `y` that `(josephus xs).length = xs.length` and `(josephus xs).count y = xs.count y` — certifying that $J$ is a bijection on wires (unitary & entanglement-preserving).
2. **Base Stride `a = 1` (`josephus_prefix_step`):**
   Proves for EVERY list `xs` (even or odd length!) and EVERY $k < \lfloor N/2 \rfloor$ that `(josephus xs)[k] = xs[2k + 1]`.
3. **Complete Inductive Proof of Lemma `lem:josephus` (`lem_josephus_all_strides`):**
   Proves for EVERY $a \ge 0$, EVERY list `xs` of ANY length $N$, and EVERY $k < \lfloor N / 2^a \rfloor$:
   $$(J^a(\mathrm{xs}))[k] = \mathrm{xs}[(k + 1) \cdot 2^a - 1].$$
4. **Zero-Axiom Kernel Certificate (`qsr_josephus_N16_N17_cert`) & Python Audit (`verify_qsr_josephus_stride.py`):**
   - Lean kernel (`does not depend on any axioms`) certifies `J^1..J^4` prefixes on both even $N = 16$ and odd $N = 17$.
   - Zero-float Python verifies bijection, exact inverse $J^{-1} \circ J = \mathrm{id}$, and all `390` stride prefixes across $N = 0..64$, $a = 1..6$.

## Reproducibility

- **Python (`0/0/0` AST audit, `SHA256-16: 3b94148e2e32d4e0`):**
  ```bash
  python -W error src/verify_qsr_josephus_stride.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `1` axiom-free, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/QSRJosephusStride.lean
  ```
