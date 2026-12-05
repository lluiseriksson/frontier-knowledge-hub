# Sweep #9795 — Quillen's Local Parameter Conjecture in Mixed Characteristic Dimension Four (`arXiv:2610.13469`, Cycle #688)

- **Date:** 2026-12-05
- **Paper:** *Quillen's local parameter conjecture in dimension four*, `arXiv:2610.13469` (`Algebraic K-Theory & Commutative Algebra / Hermitian K-Theory`)
- **Contribution:** [#9411 — `contributions/2026-12-05_quillen_local_param_dim4/NOTE.md`](../contributions/2026-12-05_quillen_local_param_dim4/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9825` | **Lemma ID:** `LEM-2026-12-05-333316047`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_quillen_local_param_dim4.py`, `-W error`, 35 exact Krull/Sp_4/Milnor-Witt checks, sha256 `f6e2ccf6cc9b7f62f1358abc28af42c6187d89f1266565bc6adb2e0f02db9cb4`) + Lean 4.36.0 (`QuillenLocalParamDim4.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `f6e2ccf6cc9b7f62f1358abc28af42c6187d89f1266565bc6adb2e0f02db9cb4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Four-dimensional local Quillen theorem (`Theorem main:quillen`): proves all finitely generated projective `R[1/r]`-modules are free for mixed-characteristic `4D` regular local rings `(R, m)`, with `Sp_4(R[1/r])` acting transitively on unimodular columns of length `4`.
Symplectic completion criterion (`Theorem bridge:criterion`, `Lemma bridge:support`): isolates `dim Spec B <= 3` with infinite residue fields and `H^3_Zar(Spec B, K_4^MW) = 0` via Zariski codimension-of-support elimination (`i > d - c`).
Symbolic `Sp_4` & Milnor-Witt verification: `verify_quillen_local_param_dim4.py` checks `35` exact relations including explicit `Sp_4(Z[x, y, z])` symplectic completions for `[1, x, y, z]^T` and `K_*^MW` cocycle associativity.
