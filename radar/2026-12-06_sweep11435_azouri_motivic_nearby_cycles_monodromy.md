# Sweep #11435 — Quadratic Euler Characteristics and Motivic Monodromy of Quasi-Homogeneous Isolated Singularities (`arXiv:2511.07668`, Cycle #993)

- **Date:** 2026-12-06
- **Paper:** *Motivic nearby cycles and their monodromy at a singular point*, `arXiv:2511.07668` (`Motivic Homotopy Theory, Quadratic Invariants & Singularity Theory`)
- **Contribution:** [#10773 — `contributions/2026-12-06_azouri_motivic_nearby_cycles_monodromy/NOTE.md`](../contributions/2026-12-06_azouri_motivic_nearby_cycles_monodromy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11465` | **Lemma ID:** `LEM-2026-12-06-333316352`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_azouri_motivic_nearby_cycles_monodromy.py`, `-W error`, 115 checks) + Lean 4.36.0 (`AzouriMotivicNearbyCyclesMonodromy.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `7b347713b4f6d5984ee3e4a9a29e5a7046403f2d183cd5a0069024b1b270b037`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Quadratic Deligne-Milnor Refinement (Section 3): computes chi_c(Psi_f 1|_p) in GW(k) via semistable strata D and A and EKL Jacobian forms.
- Motivic Picard-Lefschetz Monodromy (Section 4): computes Ayoub's monodromy operator on nearby cycles in rational Voevodsky motives for quasi-homogeneous singularities.
