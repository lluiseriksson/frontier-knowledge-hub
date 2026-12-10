# Sweep #26776 — Introducing Diffsky: A Differentiable Model of the Galaxy-Halo Connection (`arXiv:2612.09353`, Cycle #2985)

- **Date:** 2026-12-10
- **Paper:** *Introducing Diffsky: A Differentiable Model of the Galaxy-Halo Connection*, `arXiv:2612.09353` (`Astrophysics of Galaxies & Cosmology (astro-ph.GA; astro-ph.CO)`)
- **Contribution:** [#24130 — `contributions/2026-12-10_diffsky_galaxy_halo/NOTE.md`](../contributions/2026-12-10_diffsky_galaxy_halo/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26681` | **Verifier SHA-256:** `d7abda6040fac265867d090d3381181a6eeab7fbb5e2af1ae0c19157adeefa26`
- **Verification:** **CLEAN PASS** — `python -W error verify_diffsky_galaxy_halo.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiffskyGalaxyHalo.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering monotonic logistic parameter bounds, probability-preserving burst/SFH blends, and F_uno dust + photometry weights
- Formalized 20 Init-only Lean 4.36.0 theorems including affBlend_ge_lo, affBlend_le_hi, and stellar_mix_sum_preserved (ALL_ZERO_BAD)
