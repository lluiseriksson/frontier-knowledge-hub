# Sweep #14343 — Mehdi-Nezhad & Rahimi (arXiv:2611.28637): Two-Sided Continued-Fraction Criterion for Erdos-Moser (`arXiv:2611.28637`, Cycle #1231)

- **Date:** 2026-12-06
- **Paper:** *A two-sided continued-fraction criterion for the Erdos--Moser equation and Erdos's 1949 problem*, `arXiv:2611.28637` (`math.NT`)
- **Contribution:** [#13400 — `contributions/2026-12-06_mehdi_nezhad_rahimi_erdos_moser_continued_fraction/NOTE.md`](../contributions/2026-12-06_mehdi_nezhad_rahimi_erdos_moser_continued_fraction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-14373` | **Lemma ID:** `LEM-2026-12-06-333316590`
- **Verification:** **CLEAN PASS** — verify_mehdi_nezhad_rahimi_erdos_moser_continued_fraction.py PASS 431/431 + MehdiNezhadRahimiErdosMoserCF.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `543cb649cf803afbd1fe52ae023a39d8a099de821f5ea5436abbded83c023150`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 431/431 exact Fraction checks confirming 20 continued-fraction partial quotients of log(2) and Lemma lem:cf equality.
Verified rigorous j* = 3236170820 exclusion for both g=1 (< 1.857e9) and g >= 3 (> 9.9e9) against a_{j*+1} = 2307115390.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems including cf_det_step, two_m_minus_three_odd, and window_integers_at_most_two.
