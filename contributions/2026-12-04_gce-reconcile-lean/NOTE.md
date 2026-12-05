# A Quantitative Reconciliation of Conflicting Galactic Center Excess Inferences: Constructive Lean 4 Universal GCE Component Partition proving total GeV excess flux `fTot` split between unresolved point sources `1 <= fPs` and smooth/DM template `fSm` (`fPs + fSm = fTot`) satisfies `fSm < fTot` and `fTot - fPs = fSm`.

- **Original Paper:** Afeefa Anwar, Oren Pernica, Prithiga Ravichandran et al., [arXiv:2611.36862](https://arxiv.org/abs/2611.36862)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c0f887ea4fd1fb4b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gce_reconcile.py`](src/verify_gce_reconcile.py), [`lean/GceReconcile.lean`](lean/GceReconcile.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Afeefa Anwar, Oren Pernica, Prithiga Ravichandran et al. ([arXiv:2611.36862](https://arxiv.org/abs/2611.36862), *A Quantitative Reconciliation of Conflicting Galactic Center Excess Inferences*) study A Quantitative Reconciliation of Conflicting Galactic Center Excess Inferences.

## Our Verified Contribution

1. **Universal GCE Component Partition proving total GeV excess flux `fTot` split between unresolved point sources `1 <= fPs` and smooth/DM template `fSm` (`fPs + fSm = fTot`) satisfies `fSm < fTot` and `fTot - fPs = fSm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Galactic-Center-Excess Point-Source vs Smooth-Component Flux Reconciliation) (Python `0/0/0`, `c0f887ea4fd1fb4b`):** exact-Q/integer verification.
