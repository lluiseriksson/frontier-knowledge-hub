# Sweep #13869 — Gaber (arXiv:2611.32068): ell-Abundant Numbers, Parity Obstruction, and Extremal Divisor Sums (`arXiv:2611.32068`, Cycle #1202)

- **Date:** 2026-12-06
- **Paper:** *$\ell$-abundant numbers and extremal divisor sums*, `arXiv:2611.32068` (`math.NT`)
- **Contribution:** [#12956 — `contributions/2026-12-06_gaber_ell_abundant_extremal_divisor_sums/NOTE.md`](../contributions/2026-12-06_gaber_ell_abundant_extremal_divisor_sums/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13899` | **Lemma ID:** `LEM-2026-12-06-333316561`
- **Verification:** **CLEAN PASS** — verify_gaber_ell_abundant_extremal_divisor_sums.py PASS 1290/1290 + GaberEllAbundantDivisorSums.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `42f3d626d1a39c4cbe7b67427ef80f0cad96beb1698c5888498601d1878112da`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified direct divisor filtering vs multiplicative sigma_{(l)}(p^a) formula and closed identity (p-1)sigma_{(l)}(p^a) = p^{a+1} - p^l + p - 1 across primes and exponents.
Confirmed Theorem `thm:SAstructure` (exponents >= l, contiguous initial primes, weakly decreasing exponents) and strict non-inclusion S_1 != S_2 != S_3 among extremal record holders up to 2500.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving the geometric closed form, prime-power non-abundance bounds, and exact mod-2 parity laws for 2^a and odd prime powers p^b.
