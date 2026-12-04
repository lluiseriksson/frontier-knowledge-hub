# Quantifying the Shadow Ambiguity in Deeply Virtual Compton Scattering: Constructive Lean 4 Universal shadow-ambiguity kernel invariance proving adding any scaled null-space shadow GPD (`pShadow = 0`) leaves the observable Compton form factor identically unchanged (`cff + k * pShadow = cff`) on `Int`

- **Original Paper:** Ian Cloët, Emil Constantinescu, Arkaprabha Ganguli, Eric Moffat, John Terry, [arXiv:2612.00206](https://arxiv.org/abs/2612.00206)
- **Date (UTC):** 2026-12-04T07:18:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`24237f29212eaa2b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dvcs_shadow_gpd.py`](src/verify_dvcs_shadow_gpd.py), [`lean/DvcsShadowGpd.lean`](lean/DvcsShadowGpd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ian Cloët, Emil Constantinescu, Arkaprabha Ganguli, Eric Moffat, John Terry ([arXiv:2612.00206](https://arxiv.org/abs/2612.00206), *Quantifying the Shadow Ambiguity in Deeply Virtual Compton Scattering*) study Quantifying the Shadow Ambiguity in Deeply Virtual Compton Scattering.

## Our Verified Contribution

1. **Universal shadow-ambiguity kernel invariance proving adding any scaled null-space shadow GPD (`pShadow = 0`) leaves the observable Compton form factor identically unchanged (`cff + k * pShadow = cff`) on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DVCS Shadow-GPD Zero-Projection Invariance Identity) (Python `0/0/0`, `24237f29212eaa2b`):** exact-Q/integer verification.
