# Sweep #14834 — Curved Morita Deformations (`arXiv:2406.04945`, Cycle #1277)

- **Date:** 2026-12-07
- **Paper:** *Hochschild cohomology parametrizes curved Morita deformations*, `arXiv:2406.04945` (`math.KT`)
- **Contribution:** [#13871 — `contributions/2026-12-07_lehmann_curved_morita_hochschild/NOTE.md`](../contributions/2026-12-07_lehmann_curved_morita_hochschild/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14864` | **Lemma ID:** `LEM-2026-12-07-333316636`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`55/55` exact cdg matrix, HH^2(Q[u]/u^2) & R_n filtered Morita checks, SHA-256 `5d06eb5a...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `5d06eb5a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified graded cdg Bianchi identity d(c)=0, d^2(E)=[C,E], and bimodule law d_M^2(E)=C*E-E*C across non-central 3x3 Z/2-graded matrix deformations.
Computed normalized Hochschild Betti numbers [2, 1, 1, 1] for Q[u]/(u^2) with nontrivial HH^2 deformation class u^2=eps and checked t-adic associated graded Morita dimensions over Q[t]/(t^{n+1}).
Formalized 20 zero-axiom Lean 4.36.0 theorems covering dual-number k[eps]/(eps^2) ring laws, cdg curvature composition, commutator linearity, and R_n filtration exactness.
