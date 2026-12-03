# Linear-Size Logarithmic-Depth Quantum Constant Adder with One Dirty Ancilla: Zero-Axiom [] Lean 4 Dirty-Ancilla Toggle, Modular Bijection & Prefix-Tree Size

- **Original Paper:** Jingquan Luo & Lvzhou Li, [arXiv:2612.03014](https://arxiv.org/abs/2612.03014)
- **Date (UTC):** 2026-12-03T03:40:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6920659caa4e2f93`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_quantum_constant_adder_dirty_ancilla.py`](src/verify_quantum_constant_adder_dirty_ancilla.py), [`lean/QuantumConstantAdderDirtyAncilla.lean`](lean/QuantumConstantAdderDirtyAncilla.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jingquan Luo and Lvzhou Li ([arXiv:2612.03014](https://arxiv.org/abs/2612.03014), *A linear-size, logarithmic-depth quantum constant adder with one dirty ancilla*) construct an `n`-qubit quantum circuit implementing `|x> -> |(x + c) mod 2^n>` in simultaneously `O(n)` gate size and `O(log n)` depth using only a single borrowed dirty ancilla qubit.

## Our Verified Contribution

1. **Zero-Axiom `[]` Dirty-Ancilla Toggle Independence & Restoration, Universal Modular Bijection & Prefix-Tree Size (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** exact 4-gate dirty-ancilla toggle correctness: for ALL `(y, g, p : Bool)`, the sequence `CNOT(g->y), TOF(p->g), CNOT(g->y), TOF(p->g)` outputs `(y ^ p, g)` independently of the unknown dirty ancilla state `g` AND restores `g` unchanged; (b) **universal modular constant-adder unitarity/bijection**: for ALL `M > 0`, `c`, and `x < M`, adding `(M - c % M) % M (mod M)` is the exact two-sided inverse of `x -> (x + c) % M`; and (c) exact carry-lookahead binary prefix-tree identity `treeNodes d + 1 = 2^d` (linear `2^d - 1` nodes at logarithmic depth `d`).
2. **672-Case Exhaustive Reversible Adder & Dirty-Ancilla Audit (Python `0/0/0`):** Exhaustively verifies all 8 Boolean dirty-ancilla toggle states, `672` reversible modular-adder cases across `n = 1..6`, and `7` prefix-tree size/depth bounds.
