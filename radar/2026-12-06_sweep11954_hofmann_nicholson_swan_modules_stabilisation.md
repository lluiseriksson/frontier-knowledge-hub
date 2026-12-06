# Sweep #11954 — Non-Free Stably Free Swan Modules and Single-Stabilisation Failure (`arXiv:2507.21975`, Cycle #1067)

- **Date:** 2026-12-06
- **Paper:** *Swan modules and homotopy types after a single stabilisation*, `arXiv:2507.21975` (`Algebraic K-Theory, Group Rings & Homotopy Classification`)
- **Contribution:** [#11223 — `contributions/2026-12-06_hofmann_nicholson_swan_modules_stabilisation/NOTE.md`](../contributions/2026-12-06_hofmann_nicholson_swan_modules_stabilisation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11984` | **Lemma ID:** `LEM-2026-12-06-333316426`
- **Verification:** **CLEAN PASS** — 74 zero-float exact-Q/Z checks pass (SHA-256 `fe75a57eeb892b30a4fac59860876a0a7e8d7eee59f8b339e4ef75afda38b993`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Resolution of Wall Problem A4 (Thm. A): proves (N,15) over ZQ_{56} lies in SF(Q_{56}) \ F(Q_{56}) via pullback unit group computations.
- Failure of Single Stabilisation & Free Periodicity (Thm. B & C): exhibits n-complexes (n == 3 mod 4) requiring 2S^n for homotopy equivalence, and proves k-periodic cohomology != free period k via (N,9) over Q(16,5,1).
