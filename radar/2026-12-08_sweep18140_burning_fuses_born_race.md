# Sweep #18140 — Exponential Burning-Fuse Race, Gleason/Yellott Rigidity & Schrodinger Recycling (`arXiv:2612.07917`, Cycle #1468)

- **Date:** 2026-12-08
- **Paper:** *Quantum probabilities as a race of burning fuses*, `arXiv:2612.07917` (`quant-ph`)
- **Contribution:** [#16968 — `contributions/2026-12-08_burning_fuses_born_race/NOTE.md`](../contributions/2026-12-08_burning_fuses_born_race/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18170` | **Lemma ID:** `LEM-2026-12-08-333316827`
- **Verification:** **CLEAN PASS** — exact Q 1/E_j 3-outcome violation, Gamma beta, & fuse recycling conservation verifier (SHA-256 `edfb0ecd99a42a8c5358d6ec1eac437650ad94e31c1a95920303b18074869652`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Independent unit-mean exponential fuses burning at speeds p_j give P(W=i, T^* > t) = p_i exp(-t), proving Born probabilities and state-independent duration.
- Theorem 1 (Gleason/Yellott analog): non-exponential laws like 1/E_j pass N=2 yet fail N>=3 (8/15 != 1/2 on (1/2,1/4,1/4)); exponential is unique for i.i.d. N>=3 or state-independent duration.
- Coarse-grained Luders blocks act as additive exponential fuses P_k = sum p_j (unlike Weibull q != 1), and recycling l'_i = T^*, l'_j = l_j - p_j T^* preserves sum l_j generalizing Schrodinger 1944-45.
