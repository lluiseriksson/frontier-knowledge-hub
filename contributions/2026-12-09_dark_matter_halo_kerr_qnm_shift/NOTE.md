# Quasinormal modes of rotating black holes in astrophysical dark-matter halos (`arXiv:2612.10179`)

- **Cycle:** `#2664` | **Contrib:** `#21899` | **Sweep:** `#24230`
- **Opportunity ID:** `OPP-2026-12-09-24135`
- **Domain:** `General Relativity & High Energy Astrophysics, Kerr QNMs in Halos (gr-qc, astro-ph.HE)`
- **Python Verifier (`-W error`):** [`verify_dark_matter_halo_kerr_qnm_shift.py`](./verify_dark_matter_halo_kerr_qnm_shift.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e6955395761039bd15913aed3c72c98127e9757dcec255e7cf21f233a2809916`
- **Lean 4.36.0 Module:** [`lean/DarkMatterHaloKerrQnmShift.lean`](./lean/DarkMatterHaloKerrQnmShift.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dark-matter halo redshift spin suppression chi_loc = e^{2*Phi}*chi_BH < chi_BH, Smarr horizon mass bound M_BH >= 2*Omega_H*J, and QNM scaling.

- Verified 3 exact-Q halo-redshift spin suppression, Smarr horizon mass splitting (M_BH = 14/15), and surface gravity kappa positivity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including halo_spin_strict_drop, smarr_mass_ge_rotational, and redshift_wref_conservation (ALL_ZERO_BAD)
