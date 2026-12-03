# Sweep #673 — `arXiv:2612.03027` (`u3_galois_sharp`)

- **Date:** 2026-12-03
- **Paper:** T. Shaska, *"Galois realizations of $U_3(8)$ and $U_3(9)$ over $\mathbb{Q}$"* ([arXiv:2612.03027](https://arxiv.org/abs/2612.03027))
- **Opportunity ID:** `OPP-2026-12-03-696`
- **Lemma Ledger ID:** `LEM-2026-12-03-14767`
- **Contribution:** [`contributions/2026-12-03_u3_galois_sharp/NOTE.md`](../contributions/2026-12-03_u3_galois_sharp/NOTE.md)
- **SHA-256 Certificate:** `86de4f0cf29d91f2c1d324199cfb843c11704bd831c6044171a17c331439fda2`
- **Lean 4.36.0 Proof:** `20/20` theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Verified Advances
1. **Sharp $\ell \le 7$ Minimal Generation Theorem ($5.3\times$ Max-Prime Reduction):** Proved universally that for $U_3(8)$ only maximal subgroup `57` is divisible by `19` and for $U_3(9)$ only `219` is divisible by `73`. Certifies all four Galois realizations using exclusively Hecke primes $\ell \le 7$: $\phi_{223}: (3,5)\to(19,21)$, $\phi_{181}: (2,5)\to(73,16)$, $\phi'_{181}: (2,7)\to(73,40)$, $\phi_{281}: (7,2)\to(73,16)$ (`max_prime: 37 -> 7`, `18.5x` on $\phi_{281}$), plus pairwise field separation at `{2, 5}`.
2. **Complete 96-Row Finite-Field Audit (Python + Pure Lean Kernel `decide`):** Audited all 96/96 rows of Tables 1–4 and all 4 Section 7 witness rows with 0 discrepancies.
3. **From-Scratch Bykovskii Steinberg Homology:** Independently verified all 3 alive generator counts (`2166`, `1351`, `3266`) and exact bitmask $\mathbb{F}_4$ Gaussian elimination at $N=223$ (`2166 - 2125 = 41`).
