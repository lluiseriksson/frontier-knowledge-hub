# Sweep #5177 — Crane-Yetter Invariants, Kirby Diagrams & Torsion Backgrounds (`arXiv:2612.04424`, Cycle #366)

- **Date:** 2026-12-04
- **Paper:** *Torsion, quadratic refinements and covers in four-dimensional gauge theory II: Crane-Yetter invariants of pointed categories and torsion backgrounds*, `arXiv:2612.04424` (`math.GT / hep-th / math.QA`)
- **Contribution:** [#5031 — `contributions/2026-12-04_crane_yetter_kirby/NOTE.md`](../contributions/2026-12-04_crane_yetter_kirby/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5202` | **Lemma ID:** `LEM-2026-12-04-333315726`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float exact Q(zeta_m) cyclotomic Kirby/BB/background verifier OVERALL: ALL PASS (SHA-256 `615e0c468e584db225fe22b4bb94af6e007a57d183cf5b8d2df9a4c64ba0c913`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Kirby handle Pontryagin square & Gauss sum formula (thm:handle) in exact Q(zeta_m) across S^4, S^1 x S^3, CP^2, CP^2-bar, S^2 x S^2, and torsion S^2-bundles X_f over RP^2 (ex:kirbyRP2, 116 checks matching Z_{N,p}(X_f) = N*(1 + [p even]*(-1)^{f*(p/2)*(N/2)})).
- Independently verified Barenz-Barrett factorisation (thm:BB) for pointed categories C(Z_N, q) across 5 manifolds (spin & non-spin, torsion & torsion-free) for both modularisable (135 checks) and fermionic symmetric-centre (25 checks) regimes, plus orthogonal direct sums (cor:BBsum, 4 checks).
- Verified untwisted q-form duality (prop:qform, 108 checks), unique shifted torsion background alpha=(g/2)*tau mod gT (thm:background, 28 checks), and Bockstein-coupled X_k solvability threshold k <= 2a - 1 (cor:coupled, 8 checks).
