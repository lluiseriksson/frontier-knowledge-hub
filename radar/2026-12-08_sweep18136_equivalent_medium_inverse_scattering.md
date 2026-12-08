# Sweep #18136 — Equivalent-Medium Inverse Obstacle Scattering from a Single Incident Wave (`arXiv:2612.07683`, Cycle #1464)

- **Date:** 2026-12-08
- **Paper:** *Equivalent-Medium Approach to Inverse Obstacle Scattering with a Single Incident Wave*, `arXiv:2612.07683` (`math.NA`)
- **Contribution:** [#16964 — `contributions/2026-12-08_equivalent_medium_inverse_scattering/NOTE.md`](../contributions/2026-12-08_equivalent_medium_inverse_scattering/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18166` | **Lemma ID:** `LEM-2026-12-08-333316823`
- **Verification:** **CLEAN PASS** — exact Q(i) Helmholtz contrast residual & impedance coercivity verifier (SHA-256 `83be1d9822be799bb0d6e5eb9c0973fcc2b0a3968b6bcc16b9a92047c1e02bbe`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Theorem 3.2 guarantees any equivalent contrast (1 - n) reproducing a single far-field pattern must intersect closure of every disjoint obstacle D_{2,j} (soft, hard, impedance).
- Theorem 3.4 constructs exact penetrable medium 1 - n in L^2(R^2) supported in D_bar via H^2 Sobolev extension v and amplitude A > max |v|.
- Exact Helmholtz identity Delta u_tilde + k^2 n u_tilde = 0 verified algebraically in Q[i] alongside impedance Green energy coercivity.
