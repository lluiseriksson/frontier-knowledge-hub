# Sweep #9826 — Explicit Non-Elementary SL_2 Matrix over Bivariate Laurent Polynomial Rings (`arXiv:2609.04275`, Cycle #719)

- **Date:** 2026-12-05
- **Paper:** *An explicit non-elementary matrix over a bivariate Laurent polynomial ring*, `arXiv:2609.04275` (`Algebraic K-Theory, SL_2 Matrix Groups & Bruhat-Tits Trees`)
- **Contribution:** [#9442 — `contributions/2026-12-05_nonelem_matrix_bivariate_laurent/NOTE.md`](../contributions/2026-12-05_nonelem_matrix_bivariate_laurent/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9856` | **Lemma ID:** `LEM-2026-12-05-333316078`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_nonelem_matrix_bivariate_laurent.py`, `-W error`, 53 exact unipotent/determinant/valuation/GE_2 checks, sha256 `3c0e29787010f0c63ab60208ae4cde5e813eec1189ff2e1ab3129dce9b9c0005`) + Lean 4.36.0 (`NonelemMatrixBivariateLaurent.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `3c0e29787010f0c63ab60208ae4cde5e813eec1189ff2e1ab3129dce9b9c0005`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Explicit negative answer at `(n, m) = (2, 0)` (`Theorem thm:main`): settles the open Banff GE_2 question for every field `F` admitting a nontrivial discrete valuation (`Q`, `Q_p`, `F_p(t)`, `F_p((t))`).
- Explicit rank-1 unipotent family: `M_pi = I + (1/pi) [-(X-1); (Y-1)] ...` satisfies `det(M_pi) = 1`, `tr(M_pi) = 2`, `(M_pi - I)^2 = 0`, collapsing to upper/lower triangular elementary matrices at `X=1` or `Y=1`.
- Amalgam obstruction: applies Serre's amalgamated product decomposition and Abramenko's degree/valuation bounds (`Lemmas 2.6, 3.2(ii)`) to block factorizations into elementary generators.
