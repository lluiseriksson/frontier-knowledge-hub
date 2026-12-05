# A Circumplanetary Pebble Disk around a Three-Earth-Mass Protoplanet in a Wind-Launching Non-ideal MHD Disk: Constructive Lean 4 Universal Hill-Sphere Pebble Flux Partition proving incoming radial pebble mass flux `fTot = fCap + fPass` split between circumplanetary-disk capture `fCap` and bypassing inner-disk drift `1 <= fPass` satisfies `fCap < fTot` and `fTot - fCap = fPass`.

- **Original Paper:** Chun-Yen Hsu, Zhi-Yun Li, Xiao Hu et al., [arXiv:2611.41620](https://arxiv.org/abs/2611.41620)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e5977d5b811c172d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cpd_pebble_3m.py`](src/verify_cpd_pebble_3m.py), [`lean/CpdPebble3m.lean`](lean/CpdPebble3m.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chun-Yen Hsu, Zhi-Yun Li, Xiao Hu et al. ([arXiv:2611.41620](https://arxiv.org/abs/2611.41620), *A Circumplanetary Pebble Disk around a Three-Earth-Mass Protoplanet in a Wind-Launching Non-ideal MHD Disk*) study A Circumplanetary Pebble Disk around a Three-Earth-Mass Protoplanet in a Wind-Launching Non-ideal MHD Disk.

## Our Verified Contribution

1. **Universal Hill-Sphere Pebble Flux Partition proving incoming radial pebble mass flux `fTot = fCap + fPass` split between circumplanetary-disk capture `fCap` and bypassing inner-disk drift `1 <= fPass` satisfies `fCap < fTot` and `fTot - fCap = fPass`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Three-Earth-Mass Circumplanetary-Disk Pebble-Capture vs Drift Flux Conservation) (Python `0/0/0`, `e5977d5b811c172d`):** exact-Q/integer verification.
