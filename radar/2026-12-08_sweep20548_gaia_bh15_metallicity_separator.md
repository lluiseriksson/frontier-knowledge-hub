# Sweep #20548 — Gaia BH15: an ancient, massive, proto-Milky Way black hole (`arXiv:2612.11680`, Cycle #2096)

- **Date:** 2026-12-08
- **Paper:** *Gaia BH15: an ancient, massive, proto-Milky Way black hole*, `arXiv:2612.11680` (`Milky Way Abundance Archaeology & Black Hole Hosts (astro-ph.GA)`)
- **Contribution:** [#18762 — `contributions/2026-12-08_gaia_bh15_metallicity_separator/NOTE.md`](../contributions/2026-12-08_gaia_bh15_metallicity_separator/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20578` | **Verifier SHA-256:** `cdd5e5ef3d0e0361a55ee0f4fc838099f22a91aa787556297832b55445198af2`
- **Verification:** **CLEAN PASS** — `python -W error verify_gaia_bh15_metallicity_separator.py` -> `CHECKS=8`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GaiaBh15MetallicitySeparator.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 8 exact-Q [M/H] grid checkpoints confirming monotonically non-increasing separator bounds [0.05, 0.15]
- Formalized 20 Init-only Lean 4.36.0 theorems including sepExact_ge_floor, sepExact_anti, and sepExact_mid_strict (ALL_ZERO_BAD)
