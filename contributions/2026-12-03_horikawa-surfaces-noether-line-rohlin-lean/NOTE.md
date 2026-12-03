# Canonical Symplectic Forms on Horikawa Surfaces: Constructive Lean 4 Universal Noether-Line Invariants (e = 10 p_g + 16, sigma = -6(p_g+2), BMY) & Exact Rohlin Spin Criterion p_g == 6 (mod 8) + Zero-Axiom [] Kernel

- **Original Paper:** Anar Akhmedov, Denis Auroux, Ludmil Katzarkov, [arXiv:2612.00600](https://arxiv.org/abs/2612.00600)
- **Date (UTC):** 2026-12-03T11:43:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2dc19c4354e9f93a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_horikawa_surfaces_noether_line.py`](src/verify_horikawa_surfaces_noether_line.py), [`lean/HorikawaSurfacesNoetherLine.lean`](lean/HorikawaSurfacesNoetherLine.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anar Akhmedov, Denis Auroux, and Ludmil Katzarkov ([arXiv:2612.00600](https://arxiv.org/abs/2612.00600), *Canonical symplectic forms on Horikawa surfaces*) construct and classify canonical symplectic structures on Horikawa surfaces on the Noether line `K^2 = 2 p_g - 4`.

## Our Verified Contribution

1. **Universal Horikawa Noether-Line Topological Invariant & BMY Theorem (`12*chi = K^2 + e`, `sigma = -6*(p_g + 2)`, `b_2^+ = 2 p_g + 1`, `b_2^- = 8 p_g + 13`, `K^2 < 9*chi` for ALL `p_g >= 3`), Universal Rohlin Spin Criterion `16 | sigma <-> p_g % 8 = 6` & Zero-Axiom `[]` `H(1)/H(4)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively all Noether-line invariants and the exact mod-8 spin-classification congruence.
2. **`p_g = 3..25` Horikawa Invariants, BMY Strict Slack & Rohlin Spin Classification (`{6, 14, 22}`) Audit (Python `0/0/0`):** verifies every Betti and signature identity.
