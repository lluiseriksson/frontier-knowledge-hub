# Sweep #9286 — Algebraic Independence of Galois Number-Field Regulators Under WSC (`arXiv:2611.41051`, Cycle #633)

- **Date:** 2026-12-05
- **Paper:** *Algebraic independence of regulators of number fields Galois over the rational number field under the weak Schanuel conjecture (arXiv:2611.41051)*, `arXiv:2611.41051` (`Number Theory / Transcendence & Regulators`)
- **Contribution:** [#8952 — `contributions/2026-12-05_galois_regulators_weak_schanuel/NOTE.md`](../contributions/2026-12-05_galois_regulators_weak_schanuel/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9316` | **Lemma ID:** `LEM-2026-12-05-333315992`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_galois_regulators_weak_schanuel.py) passed 229 exact biquadratic unit-index, determinant reg(K_4), relative-rank, and CM Washington-index checks (`CERT_SHA256=a6035ef464f65a09bd21e02094a3cbcb8ea96734a402646b3c6e3b83405690c5`); Lean 4.36.0 (`GaloisRegulatorsWeakSchanuel.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `a6035ef464f65a09bd21e02094a3cbcb8ea96734a402646b3c6e3b83405690c5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational algebra in Q(sqrt(2), sqrt(3)) confirmed eta = sqrt(2)+sqrt(3) satisfies eta^2 = eps_3 = 5+2*sqrt(6) giving unit index I=2 and |det M_{K_4}| = 4 R_1 R_2 R_3 across 229 checks.
Verified place-extension formula r(K) - r(F) = s(F)(s_tau + t_tau - 1) + (n - 1) t(F) and CM unit-rank zero iff K imaginary quadratic.
Lean 4 GaloisRegulatorsWeakSchanuel.lean typechecked 20 theorems (0 bad axioms, CERT_SHA256 a6035ef464f65a09bd21e02094a3cbcb8ea96734a402646b3c6e3b83405690c5).
