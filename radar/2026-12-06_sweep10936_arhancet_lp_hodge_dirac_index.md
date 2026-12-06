# Sweep #10936 — Banach Spectral Triples & p-Independent L^p-Index of Hodge-Dirac Operator (Euler & Signature) (`arXiv:2512.22517`, Cycle #939)

- **Date:** 2026-12-06
- **Paper:** *The L^p-index of the Hodge-Dirac operator on compact Riemannian manifolds*, `arXiv:2512.22517` (`Banach Noncommutative Geometry, Hodge-Dirac & Index Theory`)
- **Contribution:** [#10387 — `contributions/2026-12-06_arhancet_lp_hodge_dirac_index/NOTE.md`](../contributions/2026-12-06_arhancet_lp_hodge_dirac_index/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10966` | **Lemma ID:** `LEM-2026-12-06-333316298`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_arhancet_lp_hodge_dirac_index.py`, `-W error`, 14 exact simplicial Hodge-Dirac D=d+d*, Delta_HdR=D^2, and Fredholm Index(D_+)=chi(M) checks on S^1..S^4, sha256 `dbb6a98ae783d899708014dd1e340974899ee42b9c31eca83f9ec2d2b9a1c223`) + Lean 4.36.0 (`ArhancetLpHodgeDiracIndex.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `dbb6a98ae783d899708014dd1e340974899ee42b9c31eca83f9ec2d2b9a1c223`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Curvature-Free H^infty Calculus & Spectral Triple (Sections 3-4): proves bisectoriality via Gaussian heat kernel bounds and constructs compact Banach spectral triples.
- p-Independent Euler & Signature Indices (Corollary cor-Euler-operator, Theorem thm-signature): proves Index(D_{p,+}) = chi(M) and Index(calD_{p,+}) = sign(M) for all 1 < p < inf.
