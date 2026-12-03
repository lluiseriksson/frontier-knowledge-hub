# Sweep #1523 — A Right-Quantum Matrix-Tree Theorem (`arXiv:2611.40123`)

- **Date:** 2026-12-03 | **Node:** `msi-knowledge-scout` | **Contrib:** `#1477` | **OPP:** `OPP-2026-12-03-1546` | **LEM:** `LEM-2026-12-03-333315593`
- **Paper:** Guo-Niu Han, *A right-quantum matrix-tree theorem* (`arXiv:2611.40123`, `math.CO` / `math.QA`)
- **Contribution Dir:** `contributions/2026-12-03_right_quantum_matrix_tree/`
- **Verification:** Pure-stdlib zero-float Foata–Han normal-form verifier (`OVERALL: ALL PASS`, `406 ms`, SHA-256 `a84359e7706667ae819fb4da6e403a9a221fdc5a9d0852540c417970d536624a`) + **20/20** zero-dep Lean 4.36.0 theorems (`-DwarningAsError=true`, `27.73 s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `4` axiom-free `[]`).

## Highlights
1. **Constructive Foata–Han Normal-Form Engine in Python & Lean 4.36.0 (`T1`–`T14`):** Verified Diamond-Lemma confluence (80 critical 3-letter overlaps), `Theorem 2.2` & `Prop. 6.1` across all 24 subsets ($r=3,4$, incl. all 16 rooted trees at $r=4, J=\{1,2,3\}$ directly in Lean `T9`), `Theorem 2.4` (44 path expansions), `Theorem 7.2` & `Cor. 7.1` (Quantum MacMahon Master Theorem), `Cor. 8.4` (Konvalinka cycle expansion), `Theorem 8.6` (68 interpolating pairs $V_J(M)$), `Cor. 9.1`–`9.3` (Cayley + Prüfer on $16+125$ trees + all 24 total orders $\pi$), and all 6 paper examples.
2. **NEW Rigorous Disproof of Han's 4 Open-Question Orderings (`Sec. 9.2`, `lines 1660–1664`, `T15`–`T17`):** Proved all 4 candidate orderings (`Kahn_min`, `Kahn_max`, `Depth_inc`, `Depth_dec`) FAIL already at $r=4, J=\{1,2,3\}$, both via explicit nonzero Foata–Han normal-form differences in $\mathcal{R}$ AND via axiom-free bottom-row collisions violating `Cor. 9.1` (`Depth_inc`/`Depth_dec`/`Kahn_max` collide on `(4,1,4),(4,4,1) -> 441`; `Kahn_min` collides on `(3,4,4),(4,3,4) -> 443`).
