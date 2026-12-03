# Finiteness of Shallow Logical Operators & Sharp Depth Threshold 2*ceil(log_rho d)-1: Constructive Lean 4 Lightcone Bound & Zero-Axiom rho-ary Parity-Tree Synthesis

- **Original Paper:** Yimin Lu, [arXiv:2612.02000](https://arxiv.org/abs/2612.02000)
- **Date (UTC):** 2026-12-03T01:47:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`71524212debab681`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_shallow_logical_depth.py`](src/verify_shallow_logical_depth.py), [`lean/ShallowLogicalDepthThreshold.lean`](lean/ShallowLogicalDepthThreshold.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yimin Lu ([arXiv:2612.02000](https://arxiv.org/abs/2612.02000), *Finiteness of Shallow Logical Operators and a Sharp Depth Threshold*) proves (`Theorem thm:depth`) that for any distance-`d` quantum code, depth-`h` circuits of `ρ`-local gates with `h < 2 ceil(log_ρ d) - 1` realize only finitely many logical actions up to global phase, and (`Theorem cor:critical`) that every `[[n, k, d]]` qubit stabilizer code (`k >= 1, d >= 2`) achieves a continuous one-parameter logical family at exact critical depth `h_∞(C, ρ) = 2 ceil(log_ρ d) - 1` via a `ρ`-ary parity-concentration tree.

## Our Verified Contribution

1. **Subcritical Lightcone Bound, Sharp Critical Depth & Zero-Axiom `ρ`-ary Parity-Tree Synthesis (Lean 4):** Proves constructively (`0 Classical.choice`, `4/4` theorems): (a) for EVERY `ρ >= 2, m >= 1, h < 2m - 1`, and EVERY layer `1 <= t <= h`, `min(t, h+1-t) <= m - 1` and `ρ^(min(t, h+1-t)) < d` (Knill–Laflamme correctable causal cone); (b) sharpness at `h = 2m - 1` (`t = m` achieves `d <= ρ^m`); (c) `m - 1` compression layers reduce ANY `d <= ρ^m` qubits to `<= ρ` qubits fitting inside ONE middle `ρ`-qubit gate (`(m-1) + 1 + (m-1) = 2m - 1`); AND (d) **ZERO-AXIOM (`[]`)** structural proof that `cnotCompress` concentrates the exact global `F_2` parity onto the root and `cnotUncompress (cnotCompress t) = t`!
2. **30,418-Check Lightcone & Exact `F_2` Parity-Tree Circuit Audit (Python `0/0/0`):** Audits `28,455` subcritical causal-cone bounds & `995` critical thresholds (`ρ=2..6, d=2..200`) plus `968` exact `F_2` circuit simulations verifying full state uncomputation and global `Z^{tensor d}` parity concentration.
