# Sweep #5660 — Scaled Enflo Type != Enflo Type Counterexample (`arXiv:2612.05384`, Cycle #406)

- **Date:** 2026-12-04
- **Paper:** *Scaled Enflo type is inequivalent to Enflo type in general metric spaces*, `arXiv:2612.05384` (`math.FA`)
- **Contribution:** [#5496 — `contributions/2026-12-04_scaled_enflo_type_inequivalence/NOTE.md`](../contributions/2026-12-04_scaled_enflo_type_inequivalence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5685` | **Lemma ID:** `LEM-2026-12-04-333315766`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `ef4b5562886ff59d5115480e97d4a85dd39c4632dc941ee01a597aad24424b39`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustively verified exact torus constant S_p(M_alpha; n, m)^p = 2^(-q)*n^(q-1)*m^(q-p) over all vertices of Tor_m^n across 5 parameter tuples.
Verified parabolic scale exact constant S_p(M_alpha; n, 2n) = 1/2 across p=3,5,7 and n=1..12, plus exact half-cycle unit-edge flip fraction 2/m.
Verified Remark rem:prescribed-scales submultiplicative envelope phi_k(t)=max(t, t^{q_k}) and formalized 20 constructive Lean 4.36.0 theorems (0 Classical.choice).
