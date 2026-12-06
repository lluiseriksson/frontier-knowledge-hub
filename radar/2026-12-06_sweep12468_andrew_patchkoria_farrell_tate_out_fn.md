# Sweep #12468 — Andrew-Patchkoria (arXiv:2505.21803): Farrell-Tate K-Theory of Out(F_n) (`arXiv:2505.21803`, Cycle #1136)

- **Date:** 2026-12-06
- **Paper:** *On the Farrell--Tate K-theory of Out(F_n)*, `arXiv:2505.21803` (`math.AT`)
- **Contribution:** [#11673 — `contributions/2026-12-06_andrew_patchkoria_farrell_tate_out_fn/NOTE.md`](../contributions/2026-12-06_andrew_patchkoria_farrell_tate_out_fn/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12498` | **Lemma ID:** `LEM-2026-12-06-333316495`
- **Verification:** **CLEAN PASS** — 165 zero-float Out(F_{p+1}) Farrell-Tate K_p^1 & mod-24 checks pass (SHA-256 `46413fd0b0dbbdfbd7d808d36abdfe069061eca04f2eaaca35cade8e2c6453a0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Farrell-Tate K^1 dimensions (p-7)(p-5)/24 and 24-divisibility for every integer p = 6k+-1 and all primes 5 <= p < 200.
Constructed explicit p-cycle-loop graph Gamma_p of pi_1 rank p+1 and verified the order-p homology matrix of the unique non-lifting class Phi along with theta/rose centraliser ranks.
Formalized 20 constructive Lean 4.36.0 theorems proving 12-factorizations for 6k+1 and 6k+5, exact graph ranks chi = 1 - (V - E) for Phi/rose/theta, and vcd(Out(F_n)) growth.
