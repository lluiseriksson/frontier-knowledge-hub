# Sweep #24230 — Quasinormal modes of rotating black holes in astrophysical dark-matter halos (`arXiv:2612.10179`, Cycle #2664)

- **Date:** 2026-12-09
- **Paper:** *Quasinormal modes of rotating black holes in astrophysical dark-matter halos*, `arXiv:2612.10179` (`General Relativity & High Energy Astrophysics, Kerr QNMs in Halos (gr-qc, astro-ph.HE)`)
- **Contribution:** [#21899 — `contributions/2026-12-09_dark_matter_halo_kerr_qnm_shift/NOTE.md`](../contributions/2026-12-09_dark_matter_halo_kerr_qnm_shift/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24135` | **Verifier SHA-256:** `e6955395761039bd15913aed3c72c98127e9757dcec255e7cf21f233a2809916`
- **Verification:** **CLEAN PASS** — `python -W error verify_dark_matter_halo_kerr_qnm_shift.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DarkMatterHaloKerrQnmShift.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q halo-redshift spin suppression, Smarr horizon mass splitting (M_BH = 14/15), and surface gravity kappa positivity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including halo_spin_strict_drop, smarr_mass_ge_rotational, and redshift_wref_conservation (ALL_ZERO_BAD)
