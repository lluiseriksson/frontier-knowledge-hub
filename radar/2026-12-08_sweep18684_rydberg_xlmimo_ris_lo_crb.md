# Sweep #18684 — Rydberg Atomic Receiver Near-Field Range Identifiability M >= 3 & CRB (`arXiv:2612.09788`, Cycle #1567)

- **Date:** 2026-12-08
- **Paper:** *Quantum XL-MIMO With RIS-Synthesized Local Oscillators for Near-Field Range-Angle ISAC*, `arXiv:2612.09788` (`Quantum Sensing, Array Signal Processing & Information Theory (cs.IT, quant-ph, eess.SP)`)
- **Contribution:** [#17417 — `contributions/2026-12-08_rydberg_xlmimo_ris_lo_crb/NOTE.md`](../contributions/2026-12-08_rydberg_xlmimo_ris_lo_crb/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18714` | **Lemma ID:** `LEM-2026-12-08-333316926`
- **Verification:** **CLEAN PASS** — python -W error verify_rydberg_xlmimo_ris_lo_crb.py -> CHECKS=207/207, OVERALL: ALL PASS; lean -DwarningAsError=true RydbergXlmimoRisLoCrb.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `3a14d15d53bd2f2b2f6a5dc65b4d42826bdf761b099bdc699c86950f32c92493`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact discrete moment verification across M = 1..25 vapor cells proving sigma_c^2 = Delta^2(M^2-1)/12 and sigma_{c^2}^2 = Delta^4(M^2-1)(M^2-4)/180
Exact proof that range is strictly unidentifiable for M <= 2 and retains exact rational Fisher fraction (1 - 1/M^2)(1 - 4/M^2) for M >= 3 (70/81 at M=6)
Exact mirror-source reflection distance congruence F'=(r cos theta, -r sin theta) and closed-form CRB monotonicity across M and SNR
