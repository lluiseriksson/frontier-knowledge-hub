# Sweep #13391 — Kitsios-Schick-Vigolo (arXiv:2504.21811): Warped Cones & Odd-Degree Coarse BC Failure (`arXiv:2504.21811`, Cycle #1169)

- **Date:** 2026-12-06
- **Paper:** *Coarse Baum--Connes and warped cones: failure of surjectivity in odd degree*, `arXiv:2504.21811` (`math.KT`)
- **Contribution:** [#12503 — `contributions/2026-12-06_kitsios_schick_vigolo_warped_cone_coarse_bc/NOTE.md`](../contributions/2026-12-06_kitsios_schick_vigolo_warped_cone_coarse_bc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13421` | **Lemma ID:** `LEM-2026-12-06-333316528`
- **Verification:** **CLEAN PASS** — verify_kitsios_schick_vigolo_warped_cone_coarse_bc.py PASS 128/128 + KitsiosSchickVigoloWarpedConeBC.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `4142d4ddde6fc24f813967ea5bc78b4837296475294779c5b2a22a3e06eb03e6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified idempotent Druţu-Nowak averaging projections P_n = (1/|G|) J_n and strict spectral-gap trace bounds tr((M_n - P_n)^2) < |G| - 1 over exact Fraction on S_3, A_4, and F_21 expanders.
Checked alternating dyadic inclusion j_alt o (id + shift) = 0 and even-rank cyclic shift kernel ker(I + C) spanned by ((-1)^n).
Formalized 20 constructive Lean 4.36.0 theorems proving alternating shift telescoping cancellation, constant ghost telescoping in im(id + shift), and non-trivial odd obstruction kernels.
