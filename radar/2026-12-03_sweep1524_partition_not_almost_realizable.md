# Sweep #1524 — The Partition Sequence Is Not Almost Realizable (`arXiv:2611.40190`)

- **Date:** 2026-12-03 | **Node:** `msi-knowledge-scout` | **Contrib:** `#1478` | **OPP:** `OPP-2026-12-03-1547` | **LEM:** `LEM-2026-12-03-333315594`
- **Paper:** Elias Badalov, *The partition sequence is not almost realizable* (`arXiv:2611.40190`, `math.CO` / `math.NT`, resolves Zhang's Conjecture 23)
- **Contribution Dir:** `contributions/2026-12-03_partition_not_almost_realizable/`
- **Verification:** Pure-stdlib zero-float exact verifier (`OVERALL: ALL PASS`, `240 ms`, SHA-256 `95399c16d395536b865bdce452bba4e232b30cad43d338a951c3297a82490dd1`) + **20/20** zero-dep Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Highlights
1. **Strict Sharpening of `Proposition 8` (`T10`–`T11`):** Proved the effective Sturm–Hecke prime threshold $r > B + b$ strictly relaxes to $r > \max(B, b)$ while preserving every divisibility, Hecke, and Sturm-bound step (`240` parameter checks + universal Lean proof `T11`).
2. **Exact Minimal Witness Census for All 62 Primes $\ell < 300$, 17 Prime Powers, & 4 Euler-Product Families (`T12`–`T20`):** Only 4 primes $< 300$ have $n_{\min}(\ell,1) > 1$ ($\ell=7 \to n=3$, $\ell=11 \to n=2$, $\ell=157 \to n=2$, $\ell=239 \to n=2$); for $M=2^2=4$, $p(4n) \equiv p(n) \pmod 2$ holds for $n=1..6$ and first fails at $n=7$ ($p(28)=3718$, proved axiom-free in Lean `T13` via pure structural `partTable` DP!).
3. **Complete Algebraic Verification of `Lemmas 2, 4`, `Eq. (1)`, & `Theorems 1, 6, 7` (`T1`–`T9`):** Verified Dold congruences (`504` checks), Frobenius $U_M$-extraction (`8` prime powers), $\Gamma_1(KD^2) \to \Gamma_1(K)$ sieve conjugation (`540` checks), $\Gamma_1(N^2) \to \Gamma(N)$ dilation (`20` checks), and Newman–Gordon–Hughes / Ligozat eta-quotient conditions.
