# Sweep #18148 — NSGA-II Parsimony-Merit Penalty Shifts & Real-Overlap GEMM Fidelity Gap in Imbalanced QSVM (`arXiv:2612.07788`, Cycle #1476)

- **Date:** 2026-12-08
- **Paper:** *Towards Real-World Solutions: QSVM with NSGA-II Feature Map Search for Imbalanced Classification*, `arXiv:2612.07788` (`quant-ph`)
- **Contribution:** [#16976 — `contributions/2026-12-08_nsga_qsvm_imbalanced_gram/NOTE.md`](../contributions/2026-12-08_nsga_qsvm_imbalanced_gram/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18178` | **Lemma ID:** `LEM-2026-12-08-333316835`
- **Verification:** **CLEAN PASS** — exact Q NSGA-II objective shift, O(N^2 2^n) complexity & GEMM vs complex fidelity gap verifier (SHA-256 `53768fed9077c0e8d05752b1423032ac9401ebb756acb85e250b9536493bcff1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Real-overlap GPU GEMM kernel K_GEMM = (RePsi RePsi^T + ImPsi ImPsi^T)^2 satisfies 0 <= K_GEMM <= K_exact <= 1, omitting (Im<phi|phi'>)^2 >= 0.
- Coupled NSGA-II parsimony complexity g = (G/n_q)(1+M^2) and opposite merit/cost penalty shifts M* = M + p, g* = g - p preserve exact balanced trade-off invariant.
- Exact statevector/GEMM scaling O(N*L*2^n) + O(N^2*2^n) verified across 21,600 imbalanced training samples and 284,807:492 fraud ratio.
