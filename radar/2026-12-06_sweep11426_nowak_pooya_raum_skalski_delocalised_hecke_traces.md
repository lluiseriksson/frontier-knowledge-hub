# Sweep #11426 — Delocalised Traces on Right-Angled Hyperbolic Hecke Algebras and Faithful K-Theory Pairing (`arXiv:2511.22164`, Cycle #984)

- **Date:** 2026-12-06
- **Paper:** *Delocalised traces on Hecke algebras of right-angled, hyperbolic type*, `arXiv:2511.22164` (`Noncommutative Geometry, Operator Algebras & Coxeter Groups`)
- **Contribution:** [#10764 — `contributions/2026-12-06_nowak_pooya_raum_skalski_delocalised_hecke_traces/NOTE.md`](../contributions/2026-12-06_nowak_pooya_raum_skalski_delocalised_hecke_traces/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11456` | **Lemma ID:** `LEM-2026-12-06-333316343`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_nowak_pooya_raum_skalski_delocalised_hecke_traces.py`, `-W error`, 40 checks) + Lean 4.36.0 (`NowakPooyaRaumSkalskiDelocalisedHeckeTraces.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `aafae3f55a81d3402ffbf02585bb31ae61c4cbf72be4ecf644de16cab33e091d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Cocentre & Smooth Hecke-Schwartz Algebras (Theorems A-B): constructs dense holomorphically closed S(W,S,q) extending all conjugacy-class delocalised traces.
- Explicit Faithful K-Theory Pairing (Theorem C): computes phi_C(p_D) explicitly in terms of (q_s^{1/2} + q_s^{-1/2})^{-1} and (1 + q_s)^{-1}, proving faithfulness on K_0.
