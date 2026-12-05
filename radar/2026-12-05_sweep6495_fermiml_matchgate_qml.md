# Sweep #6495 — FermiML Matchgate QML Benchmarks, Exact Pfaffian-Det Overlaps & NIF-Ising (`arXiv:2611.31458`, Cycle #463)

- **Date:** 2026-12-05
- **Paper:** *A fermionic framework for quantum machine learning benchmarks*, `arXiv:2611.31458` (`quant-ph / cs.LG`)
- **Contribution:** [#6282 — `contributions/2026-12-05_fermiml_matchgate_qml/NOTE.md`](../contributions/2026-12-05_fermiml_matchgate_qml/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6520` | **Lemma ID:** `LEM-2026-12-05-333315823`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `db339b259d05d3fc7cee404aee9d9400e52e0def3342b7f0083925f6f55e3651`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 3 exact SO(2n) Cayley rational pairs (n=2, 3) satisfy det(R)=1, Gamma^2=-I_{2n}, Bravyi minor-sum squared = det(I - G G'), kappa_2 = -2^{-(n+1)} Tr(G G'), and sector norms 2^{-n}C(n, p).
Confirmed block determinant det(G(A,B)) = det(A)det(B) = 1 on Pythagorean rotations and doubled-mode |0>->|00>, |1>->|11> embedding accounting for PQC vs fPQC tying on 28/31 classification configurations.
Audited Table 2 totals (120 points, 71,840 runs), NIF-Ising scaling (binom(n,2) couplings, K(2n^2-n) SPTM weights), and quantum leadership on AG News (89.8%), CIFAR2 (85.5%), Fashion (87.8%) across 20 zero-axiom Lean 4.36.0 theorems.
