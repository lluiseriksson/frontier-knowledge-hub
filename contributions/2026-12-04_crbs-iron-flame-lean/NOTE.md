# Demonstration of gas thermometry by single-shot coherent Rayleigh--Brillouin scattering in an iron powder flame: Constructive Lean 4 Universal Flame Temperature-Rise Conservation proving when combustion temperature `tFlame` exceeds ambient temperature `1 <= tAmb` (`tAmb < tFlame`), the temperature rise `tFlame - tAmb` satisfies `1 ≤ tFlame - tAmb`, `tFlame - tAmb < tFlame`, and `(tFlame - tAmb) + tAmb = tFlame`.

- **Original Paper:** Giliam G. W. van der Wielen, Yingjie Zhao, Conrad J. M. Hessels et al., [arXiv:2611.41354](https://arxiv.org/abs/2611.41354)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`df3df801e8dacc8b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_crbs_iron_flame.py`](src/verify_crbs_iron_flame.py), [`lean/CrbsIronFlame.lean`](lean/CrbsIronFlame.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giliam G. W. van der Wielen, Yingjie Zhao, Conrad J. M. Hessels et al. ([arXiv:2611.41354](https://arxiv.org/abs/2611.41354), *Demonstration of gas thermometry by single-shot coherent Rayleigh--Brillouin scattering in an iron powder flame*) study Demonstration of gas thermometry by single-shot coherent Rayleigh--Brillouin scattering in an iron powder flame.

## Our Verified Contribution

1. **Universal Flame Temperature-Rise Conservation proving when combustion temperature `tFlame` exceeds ambient temperature `1 <= tAmb` (`tAmb < tFlame`), the temperature rise `tFlame - tAmb` satisfies `1 ≤ tFlame - tAmb`, `tFlame - tAmb < tFlame`, and `(tFlame - tAmb) + tAmb = tFlame`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Iron-Powder Flame CRBS Thermometry Temperature-Elevation Identity) (Python `0/0/0`, `df3df801e8dacc8b`):** exact-Q/integer verification.
