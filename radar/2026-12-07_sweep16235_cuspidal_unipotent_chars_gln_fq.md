# Sweep #16235 — Cuspidal & Unipotent Characters of GL_n(F_q) (`arXiv:2612.06982`, Cycle #1343)

- **Date:** 2026-12-07
- **Paper:** *Cuspidal and Unipotent Characters of GL_n(F_q)*, `arXiv:2612.06982` (`math.RT/math.GR`)
- **Contribution:** [#15188 — `contributions/2026-12-07_cuspidal_unipotent_chars_gln_fq/NOTE.md`](../contributions/2026-12-07_cuspidal_unipotent_chars_gln_fq/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16265` | **Lemma ID:** `LEM-2026-12-07-333316702`
- **Verification:** **CLEAN PASS** — 116/116 exact rational scalar product, hook-degree, and cuspidal Mobius checks pass (SHA-256 `0ec897f8b87ff1d119f7fea0e58abcff9577f89719a92bd3e106955ff49f2920`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Jing-Wu Proposition 2 Frobenius power-sum scalar product <p_lam(f), p_lam(f)> = z_lam(q^{-|f|}) q^{-|lam||f|} over exact Fraction across n=1..4, q=2,3,5.
- Verified exact integer hook-length unipotent degrees chi^lam(1) dividing |GL_n(F_q)|, including trivial=1 and Steinberg q^{n(n-1)/2}, for n=1..5, q=2..5.
- Verified Witt/Mobius cuspidal irreducible character counts across n=1..6 and q in {2,3,4,5,7}.
