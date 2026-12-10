# Introducing Diffsky: A Differentiable Model of the Galaxy-Halo Connection (`arXiv:2612.09353`)

- **Cycle:** `#2985` | **Contrib:** `#24130` | **Sweep:** `#26776`
- **Opportunity ID:** `OPP-2026-12-10-26681`
- **Domain:** `Astrophysics of Galaxies & Cosmology (astro-ph.GA; astro-ph.CO)`
- **Python Verifier (`-W error`):** [`verify_diffsky_galaxy_halo.py`](./verify_diffsky_galaxy_halo.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d7abda6040fac265867d090d3381181a6eeab7fbb5e2af1ae0c19157adeefa26`
- **Lean 4.36.0 Module:** [`DiffskyGalaxyHalo.lean`](./DiffskyGalaxyHalo.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sigmoid affine response bounds [P_min, P_max], composite stellar-age mixture PDF normalization eq:stellaragepdf_composite, dust attenuation transmission bounds F_uno <= F_dust <= 1 eq:funo, and halo photometry sum linearity eq:pred.

- Verified 3 exact-Q suites covering monotonic logistic parameter bounds, probability-preserving burst/SFH blends, and F_uno dust + photometry weights
- Formalized 20 Init-only Lean 4.36.0 theorems including affBlend_ge_lo, affBlend_le_hi, and stellar_mix_sum_preserved (ALL_ZERO_BAD)
