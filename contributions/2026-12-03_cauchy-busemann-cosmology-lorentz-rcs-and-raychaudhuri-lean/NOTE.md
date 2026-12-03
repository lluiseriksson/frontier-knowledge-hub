# Cosmological Volume & Area Theorems via the Cauchy Busemann Function: Constructive Lean 4 Universal Lorentzian Reverse Cauchy-Schwarz, Discrete Raychaudhuri Hubble Ceiling & Zero-Axiom [] 3+1D Twin-Paradox Kernel

- **Original Paper:** E. Minguzzi, [arXiv:2611.38933](https://arxiv.org/abs/2611.38933)
- **Date (UTC):** 2026-12-03T07:03:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`29822cc47cab8ccf`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_cauchy_busemann_cosmology_vol.py`](src/verify_cauchy_busemann_cosmology_vol.py), [`lean/CauchyBusemannCosmologyVol.lean`](lean/CauchyBusemannCosmologyVol.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

E. Minguzzi ([arXiv:2611.38933](https://arxiv.org/abs/2611.38933), *Volume and area theorems for cosmological spacetimes via the Cauchy Busemann function*) analyzes future timelike complete cosmological spacetimes via `b`-calibrated maximally aging timelike rays and proves volume and area monotonicity theorems.

## Our Verified Contribution

1. **Universal 1+1D Lorentzian Reverse Cauchy-Schwarz Identity, Discrete Raychaudhuri Hubble Ceiling & Zero-Axiom `[]` 3+1D Twin-Paradox Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal exact Lorentzian Reverse Cauchy-Schwarz `(u_0 v_0 - u_1 v_1)^2 - (u_0^2 - u_1^2)(v_0^2 - v_1^2) = (u_0 v_1 - u_1 v_0)^2 >= 0` (maximally aging `b`-calibrated rays attain equality!); (b) universal discrete Raychaudhuri focusing ceiling: `a(t+2) - 2*a(t+1) + a(t) <= 0` forces `a(t) <= a(0) + (a(1) - a(0))*t` for EVERY `t : Nat`; and (c) **ZERO-AXIOM `[]`** exact 3+1D Pythagorean twin-paradox kernel `Q(u_1 + u_2) = 75 > 49 = (4 + 3)^2`.
2. **36-Pair Exact 3+1D Lorentzian Reverse Triangle & 20-Step SEC Volume-Ceiling Audit (Python `0/0/0`):** Checks all 36 pairs of exact Pythagorean timelike 4-vectors (8 collinear equalities, 28 strict inequalities) and 20-step concave FLRW volume bounds.
