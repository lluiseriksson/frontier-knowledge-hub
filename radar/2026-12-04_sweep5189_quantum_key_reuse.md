# Sweep #5189 — Quantum Key Reuse Copy Thresholds (`arXiv:2612.05730`, Cycle #378)

- **Date:** 2026-12-04
- **Paper:** *Perfect Secrecy under Quantum Key Reuse: Copy Thresholds, Onset, and Noise*, `arXiv:2612.05730` (`cs.IT / quant-ph`)
- **Contribution:** [#5043 — `contributions/2026-12-04_quantum_key_reuse/NOTE.md`](../contributions/2026-12-04_quantum_key_reuse/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5214` | **Lemma ID:** `LEM-2026-12-04-333315738`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float cyclotomic Q[z]/(Phi_K(z)), exact Q(i) Dicke block spectrum, & rational isqrt bounds ALL PASS (SHA-256 `27104edc1d37bbc2dc2bc101344a91bdda67b3e8ce864b0dd092593b58c5ad0b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified `d_0 = K / gcd(K, g)` and copy threshold `t_max = d_0 - 1` identically in exact cyclotomic quotient `Q[z]/(Phi_K(z))` across `(1,3), (2,5), (2,6), (4,12), (3,7)`.
- Verified exact `(t+1) x (t+1)` congruence-block rank <= 2 and eigenvalue closed form `q_c^2 - |a_c(delta)|^2 = 4 sum b_r b_s sin^2((r-s)delta/2)` using rational Pythagorean circle points.
- Verified `rem:discipline` benchmark `(g=2, K=5, t=10, delta=pi) => Delta_10 in (0.509, 0.511)` (`0.5099`) and exact half-secrecy table `t_{1/2} = [2, 4, 7, 10, 15, 20, 25, 32, 39, 47, 56, 66, 76]` for `g=1, K=2..14` via global envelope upper bounds + explicit rational witnesses.
- Verified Fejer Laurent kernel identity `W(z_0) <= 1/(t+1)`, Choi rank `(t+1)^2` vs phase keys `t+1`, dephasing asymmetry ratio `(eta/2)^{d_0-1}`, Bernoulli N-round union bound, and hardware `K=5,3` herald thresholds (`1/16` vs `1/4`) & `4^{d_0-1}` scaling.
