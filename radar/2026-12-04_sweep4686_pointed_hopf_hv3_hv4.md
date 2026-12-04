# Sweep #4686 — Pointed Hopf Algebras over Non-Abelian Groups, II (`arXiv:2612.06253`, Cycle #312 — **5,200th Theorem Milestone**)

- **Date:** 2026-12-04
- **Authors & Paper:** Iván Angiono & Omar Steven Gutiérrez (FaMAF–CIEM, CONICET), *Pointed Hopf algebras over non-abelian groups with decomposable braidings, II*, `arXiv:2612.06253` (`math.QA` / `math.RA`)
- **Contribution:** [#4584 — `contributions/2026-12-04_pointed_hopf_hv3_hv4/NOTE.md`](../contributions/2026-12-04_pointed_hopf_hv3_hv4/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4709` | **Lemma ID:** `LEM-2026-12-04-333315672`
- **Verification:** Clean pass audit — pure-stdlib zero-float $\Q[\omega, q_1^{\pm 1}]$ exact verifier `OVERALL: ALL PASS` (`58 ms`, SHA-256 `9c5484b190fcb9f8d3657b54c010773f03cd07bf3ee6a9e973f01d484b6c01c6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Quandle, 2-Cocycle & Yang–Baxter Verification (`T3`–`T8`):** Exhaustively certified both 5-element racks ($\HV$ and $\HVc$) across all $125$ triples for self-distributivity, idempotency, braided 2-cocycle identities, full $V^{\otimes 3}$ braid equation, and braided self-duality involutions (`Lemmas 2.2, 2.4`).
2. **Minimal Presentations & PBW Dimension $2304 = 2^8 \cdot 3^2$ (`T1`–`T2`, `T15`–`T16`, `T19`):** Independently solved graded linear presentations of $\FK_3$ (`dims 1,3,4,3,1 -> 12`) and skew-derivation kernels (`Lemmas 3.2, 3.3, 3.5, 3.6`), verifying the $4 \cdot 12 \cdot 4 \cdot 12 = 2304$ dimension decomposition and 15-generator minimal sets (`Theorems 3.1, 3.4`).
3. **Andruskiewitsch–Schneider Conjecture & Cleft Liftings (`T9`–`T14`, `T17`–`T18`, `T20`):** Verified characteristic-0 trivial-braiding nilpotency (`Lemma 5.1`), non-coincidence $g_r \notin \{g_i\}$ in finite $S_3 \times C_4$, and exact parameter constraints (`q1^2 q2 = 1`, `qt1^4 = 1`, `Remark 6.5`).
