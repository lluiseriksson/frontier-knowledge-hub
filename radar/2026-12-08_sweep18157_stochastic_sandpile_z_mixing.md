# Sweep #18157 — Signed Harmonic Eigenfunctions, [-1/3, 3/5] Spectral Gap & 4|m Collapse in Z Stochastic Sandpile (`arXiv:2612.07571`, Cycle #1485)

- **Date:** 2026-12-08
- **Paper:** *Stochastic sandpile on Z mixes in linear time*, `arXiv:2612.07571` (`math.PR`)
- **Contribution:** [#16985 — `contributions/2026-12-08_stochastic_sandpile_z_mixing/NOTE.md`](../contributions/2026-12-08_stochastic_sandpile_z_mixing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18187` | **Lemma ID:** `LEM-2026-12-08-333316844`
- **Verification:** **CLEAN PASS** — exact Q Markov P_m matrix, signed harmonic eigenfunctions & sharpness family verifier (SHA-256 `a39e1c69221e7adc81683a4ee102d1394d0abd689350a3857fa0a06476575794`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact absorbing Markov matrices P_m verify P_m f_delta = lambda_delta f_delta across all 2^{m-1} sign pairs for m=3,4 with eigenvalues in [-1/3, 3/5].
- Adjacent minus family attains (3m^2-9m+4)/((m+1)(5m-12)) = 3/5 - 8(3m-7)/(5(m+1)(5m-12)) -> 3/5 asymptotically.
- Length divisibility 4|m forces interior zero h(q+1)=0 collapsing {f_delta} below basis dimension, whereas 4 !| m gives a full complete eigenbasis.
