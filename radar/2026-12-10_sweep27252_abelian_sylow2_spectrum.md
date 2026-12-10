# Sweep #27252 — On Recognition by Spectrum for Almost Simple Groups with Abelian Sylow 2-Subgroups (`arXiv:2612.09292`, Cycle #3016)

- **Date:** 2026-12-10
- **Paper:** *On Recognition by Spectrum for Almost Simple Groups with Abelian Sylow 2-Subgroups*, `arXiv:2612.09292` (`Group Theory (math.GR)`)
- **Contribution:** [#24531 — `contributions/2026-12-10_abelian_sylow2_spectrum/NOTE.md`](../contributions/2026-12-10_abelian_sylow2_spectrum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27157` | **Verifier SHA-256:** `43a5ec2bf4a1cea485a1057773b795b81c98be65c86796fca43bb59f11b26a31`
- **Verification:** **CLEAN PASS** — `python -W error verify_abelian_sylow2.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AbelianSylow2Spectrum.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering M(v,u,A,w) group associativity over M_2(Q), Steinberg cocycle linear conservation, and odd-prime solvable spectrum orders
- Formalized 20 Init-only Lean 4.36.0 theorems including m_group_w_assoc, steinberg_norm_mid1, and l2q_diff_of_squares (ALL_ZERO_BAD)
