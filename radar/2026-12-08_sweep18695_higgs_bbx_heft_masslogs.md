# Sweep #18695 — O(alpha_s^4) y_b y_t Mass-Suppressed Double Logs & Non-Abelian Departure (`arXiv:2612.09776`, Cycle #1578)

- **Date:** 2026-12-08
- **Paper:** *Higgs decays to b-quarks through O(alpha_s^4) and b-mass effects*, `arXiv:2612.09776` (`Perturbative Quantum Chromodynamics, Higgs Physics & Resummation (hep-ph)`)
- **Contribution:** [#17428 — `contributions/2026-12-08_higgs_bbx_heft_masslogs/NOTE.md`](../contributions/2026-12-08_higgs_bbx_heft_masslogs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18725` | **Lemma ID:** `LEM-2026-12-08-333316937`
- **Verification:** **CLEAN PASS** — python -W error verify_higgs_bbx_heft_masslogs.py -> CHECKS=218/218, OVERALL: ALL PASS; lean -DwarningAsError=true HiggsBbxHeftMasslogs.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `4cb3072db82b1cef7e39cc60d27d40ad203098f3a2944d4138fad3d638276b7d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational verification of O(alpha_s^2 L_m^4) non-Abelian departure: form factor g_2*(C_A - C_F)^2 minus y_b y_t width coefficient equals C_A*(3*C_A - 4*C_F)/360 (11/360 in SU(3), zero at C_A=0)
Exact factorial recurrence proof for double-log form-factor series g(z) = sum 2^{j+1} j!/(2j+2)! z^j up to j=25 and opposite-sign KLN cancellation between b-bbar-X and X_light
Exact polynomial proof of logarithmic mass-derivative invariance m_Q d/dm_Q (m_Q L_m^{2n}) = m_Q L_m^{2n} + 4n m_Q L_m^{2n-1} transferring leading double logs to gg -> Z*H
