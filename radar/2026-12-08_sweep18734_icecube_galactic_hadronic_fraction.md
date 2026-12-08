# Sweep #18734 — Galactic Hadronic Fraction eta in [0.13, 0.15], Horizon Scaling & CRINGE Template Audit (`arXiv:2612.09729`, Cycle #1617)

- **Date:** 2026-12-08
- **Paper:** *New constraints on hadronic Galactic sources using IceCube data*, `arXiv:2612.09729` (`High-Energy Astroparticle Physics, Neutrino Astronomy & Galactic Cosmic Rays (astro-ph.HE)`)
- **Contribution:** [#17467 — `contributions/2026-12-08_icecube_galactic_hadronic_fraction/NOTE.md`](../contributions/2026-12-08_icecube_galactic_hadronic_fraction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18764` | **Lemma ID:** `LEM-2026-12-08-333316976`
- **Verification:** **CLEAN PASS** — python -W error verify_icecube_galactic_hadronic_fraction.py -> CHECKS=14/14, OVERALL: ALL PASS; lean -DwarningAsError=true IcecubeGalacticHadronicFraction.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `479651a72cae4ffe558360796824ee05bce68cc5cb288d7b808bb1774e310607`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational power-law proof isolating CRINGE's mean-energy mismatch <E>_inf = 13/3 TeV (4.33 TeV) vs Vecchiotti 1-100 TeV <E>_V22 = 13/4 TeV (3.25 TeV) and the 36% inner-plane template deficit (0.64 / 0.67 vs 1.76 outer)
Exact linear diffuse-plus-source decomposition phi_tot(eta) = phi_diff + eta*phi_src with 6-fold all-flavour hadronic link (2x per flavour at 2*E_nu) pinning hadronic fraction eta = 0.13-0.15 across LHAASO & CRINGE priors
Exact inverse luminosity-horizon scaling theorem proving smaller mean photon energy expands source detection reach D_bar^2 and decreases residual diffuse tension
