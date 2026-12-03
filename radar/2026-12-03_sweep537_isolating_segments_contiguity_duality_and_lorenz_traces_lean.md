# Sweep #537 — Detecting Periodic Orbits & Lorenz-Like Chaos: Zero-Axiom Lean 4 prop:contig Time-Reversal Duality & Exact Lorenz 2^n / Golden-Mean Lucas Periodic-Orbit Trace Laws (`arXiv:2612.02185`)

- **Date (UTC):** 2026-12-03T01:47:28Z
- **Original author(s):** Marian Mrozek, Roman Srzednicki & Thomas Wanner ([arXiv:2612.02185](https://arxiv.org/abs/2612.02185))
- **Contribution:** `contributions/2026-12-03_isolating-segments-contiguity-duality-and-lorenz-traces-lean` (#521)
- **Verification:** Python `0/0/0` (`2be4fb585e93fde6`), Lean 4.36.0 `2/2` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Zero-Axiom `prop:contig` Duality & Exact Lorenz/Golden-Mean Orbit Traces (Lean 4 `2/2`, `0 Classical.choice`, `1` axiom-free):** proves time-reversal symmetry & self-contiguity with `[]` axioms, plus `Tr(A_L^{n+1}) = 2^{n+1}` and `Tr(A_G^n) = L_n` for all `n`.
  - **Isolating-Segment & Symbolic-Chaos Audit (`0/0/0`):** verifies `16` duality checks, a 4-cycle contiguous chain, and `28` exact periodic-orbit trace counts.
