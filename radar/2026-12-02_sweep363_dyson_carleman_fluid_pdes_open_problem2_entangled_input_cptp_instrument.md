# Sweep #363 — Dyson-Carleman Quantum Fluid PDEs: Constructive Resolution of Open Problem 2 (m-Copy CPTP Instrument, Exact 2-Mode r/(2r-1) -> 1/2 & >=74% Entangled-Input Tax Cut on 1D Burgers) (`arXiv:2612.02172`)

- **Date (UTC):** 2026-12-02T17:16:26Z
- **Original author(s):** Mehul Pandita, Soumyadip Das, Frédéric Cadet & Jingbo B. Wang ([source](https://arxiv.org/abs/2612.02172))
- **Contribution:** `contributions/2026-12-02_dyson-carleman-fluid-pdes-open-problem2-entangled-input-cptp-instrument` (#345)
- **Verification:** Python `0/0/0` (`4056ddef65583c09`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Complete Constructive Resolution of Open Problem 2 (Section V — Entangled / Non-Product Initial States):** constructs an explicit `m`-copy trace-nonincreasing CPTP instrument `E_m` via exact symmetric-subspace block encoding that handles arbitrary entangled/mixed inputs without tensor-product initial-state preparation.
  - **Exact Two-Mode Eigenvalue Peak Formula `r / (2r - 1) -> 1/2`:** proves constructively in Lean 4 the exact Dicke/two-mode eigenvalue ceiling `r / (2r - 1)` approaching `1/2` monotonically as `r -> infinity`.
  - **Exact 1D Burgers `Z_4` 3-Copy Spectral Certificate (`>= 74%` Entangled-Input Tax Cut):** certifies via exact integer 5x5 Sylvester principal minors in the Lean 4 kernel (`ZERO-AXIOM`) that the 3-copy Burgers operator eigenvalue satisfies `(4 + sqrt(6))/3 < 9/4 < 4`, slashing `>= 74%` of the entangled-input normalization tax!
