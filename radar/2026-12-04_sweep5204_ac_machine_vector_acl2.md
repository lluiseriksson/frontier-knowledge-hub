# Sweep #5204 — Complex-to-Vector AC Machine Derivations in ACL2 (`arXiv:2612.05752`, Cycle #393)

- **Date:** 2026-12-04
- **Paper:** *Mechanized Verification of Complex-to-Vector Derivations in a Three-Phase AC Machine Model*, `arXiv:2612.05752` (`cs.LO`)
- **Contribution:** [#5059 — `contributions/2026-12-04_ac_machine_vector_acl2/NOTE.md`](../contributions/2026-12-04_ac_machine_vector_acl2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5229` | **Lemma ID:** `LEM-2026-12-04-333315753`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float Python verifier (`OVERALL: ALL PASS`) (SHA-256 `16f561d998a0af3449b6aa86f9209d6938cdaf17ee43532e6fca827418347706`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Eqs. (6)-(9) planar dot/cross identities and balanced three-phase space-vector magnitude |ik|^2 = (9/4)(i0^2 + (1/3)(i1-i2)^2) symbolically and across 20 exact Q(sqrt 3) current configurations.
- Verified the three-phase collapse lemma both concretely in Q(sqrt 3) and generically for arbitrary non-real omega^2 + omega + 1 = 0 (u = -1/2, 4v^2 = 3, with (2x+1)^2 + 3 >= 3 eliminating the real branch).
- Verified the torque sign correction Im(i_s conj(i_r e^{j eps})) = i_s x (i_r e^{+j eps}) symbolically in the 10-variable trig polynomial ring and confirmed non-vacuity at eps = 2pi/3 (-sqrt(3) difference from -j eps).
