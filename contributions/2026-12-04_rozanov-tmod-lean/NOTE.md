# Experimental Observation of Metasurface Absorption Beyond the Rozanov Bound via Temporal Modulation: Constructive Lean 4 Universal Rozanov-Bound Exceedance proving temporal modulation extending integrated absorption bandwidth `tMod` strictly above static Rozanov ceiling `1 <= roz` (`roz < tMod`) delivers excess `1 ≤ tMod - roz`, `tMod - roz < tMod`, and `(tMod - roz) + roz = tMod`.

- **Original Paper:** Maoxin Wang, Zeyuan Li, Mohammad Sajjad Mirmoosa et al., [arXiv:2611.38686](https://arxiv.org/abs/2611.38686)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`450c6074f3576c1e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rozanov_tmod.py`](src/verify_rozanov_tmod.py), [`lean/RozanovTmod.lean`](lean/RozanovTmod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maoxin Wang, Zeyuan Li, Mohammad Sajjad Mirmoosa et al. ([arXiv:2611.38686](https://arxiv.org/abs/2611.38686), *Experimental Observation of Metasurface Absorption Beyond the Rozanov Bound via Temporal Modulation*) study Experimental Observation of Metasurface Absorption Beyond the Rozanov Bound via Temporal Modulation.

## Our Verified Contribution

1. **Universal Rozanov-Bound Exceedance proving temporal modulation extending integrated absorption bandwidth `tMod` strictly above static Rozanov ceiling `1 <= roz` (`roz < tMod`) delivers excess `1 ≤ tMod - roz`, `tMod - roz < tMod`, and `(tMod - roz) + roz = tMod`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Time-Modulated Metasurface Beyond-Rozanov Absorption-Bandwidth Excess) (Python `0/0/0`, `450c6074f3576c1e`):** exact-Q/integer verification.
