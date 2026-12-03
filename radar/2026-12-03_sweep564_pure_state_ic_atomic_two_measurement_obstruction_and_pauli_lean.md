# Sweep #564 — Informational Completeness for Pure Quantum States: Constructive Lean 4 Atomic 2-Measurement Conjugation Obstruction, Z[i] Phase Invariance & 4-Measurement Pauli Identity (`arXiv:2612.01251`)

- **Date (UTC):** 2026-12-03T02:44:32Z
- **Original author(s):** Lukas Liehr, Daniel Omer, Ben Pineau & Mitchell A. Taylor ([arXiv:2612.01251](https://arxiv.org/abs/2612.01251))
- **Contribution:** `contributions/2026-12-03_pure-state-ic-atomic-two-measurement-obstruction-and-pauli-lean` (#548)
- **Verification:** Python `0/0/0` (`7f5d93a5ffda5406`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Atomic 2-Measurement Obstruction & Pauli Tomography Identity (Lean 4 `4/4`, `0 Classical.choice`):** proves complex conjugation preserves all real-matrix Born intensities on `ℤ[i]^2` while `(1,i)` vs `(1,-i)` are phase-inequivalent, plus unit-phase invariance and `X^2+Y^2+Z^2=N^2`.
  - **276-Check Exact `ℤ[i]` Phase-Retrieval Audit (`0/0/0`):** verifies 144 conjugation obstructions, 96 phase checks, and 36 Pauli checks.
