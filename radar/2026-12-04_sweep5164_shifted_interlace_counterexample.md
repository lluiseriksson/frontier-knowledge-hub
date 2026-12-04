# Sweep #5164 — Counterexample to Unimodality of Shifted Vertex-Nullity Interlace Polynomial (`arXiv:2612.05747`, Cycle #353)

- **Date:** 2026-12-04
- **Paper:** *A Counterexample to the Unimodality of the Shifted Vertex-Nullity Interlace Polynomial*, `arXiv:2612.05747` (`math.CO`)
- **Contribution:** [#5018 — `contributions/2026-12-04_shifted_interlace_counterexample/NOTE.md`](../contributions/2026-12-04_shifted_interlace_counterexample/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5189` | **Lemma ID:** `LEM-2026-12-04-333315713`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float GF(2) brute-force (N=14, 16384 subgraphs) + exact H(2976) formula verification + exact binomial-suffix Fourier & alternating-form DP on G(84) (SHA-256 `c4212b9606bffd00f8a60d7bc59cbaa74765f87fb12e6197d8ce61d1ee910e21`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- **Independent GF(2) Cross-Check (`N=14`)**: Enumerated all $2^{14}=16,384$ induced subgraphs of $H(2,2)$ over $\mathbb{F}_2$, verifying exact agreement across all $c_0\dots c_{14}$ with eq. (2).
- **Theorem 2 (`H(2976)`, `m=81, n=29`)**: Reproduced from scratch the exact integer floors $\lfloor 10^{12}c_k(H)/2^{2976}\rfloor = (87763332120, 87660308069, 88049150884)$ for $k=3,4,5$, proving $c_3(H) > c_4(H) < c_5(H)$ and refuting ABS Conjecture 57 explicitly.
- **Theorem 1 (`G(84)`, `|A|=48, |B|=36, |C|=12`)**: Computed exact rational $\mu_3\approx 1.315\times 10^{-4}$, $\mu_5\approx 2.032\times 10^{-4}$, rank-1 Fourier variances $V_{1,3}\approx 9.253\times 10^{-11}$ and $V_{1,5}\approx 4.316\times 10^{-11}$, Cantelli bounds $<15792/10^6$ and $<5499/10^6$, connectivity failure $<36/10^6$, and success probability $>0.9786$.
