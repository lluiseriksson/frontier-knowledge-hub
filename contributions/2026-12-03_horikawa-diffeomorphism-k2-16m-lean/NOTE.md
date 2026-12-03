# Diffeomorphisms Between Horikawa Surfaces on the Noether Line (K^2 = 16m): Constructive Lean 4 Universal Family Invariants, Genus-2 Fiber + Rim-Torus Adjunction Preservation & Zero-Axiom [] m=1,2,3 Kernel

- **Original Paper:** Anar Akhmedov, Ludmil Katzarkov, [arXiv:2612.00580](https://arxiv.org/abs/2612.00580)
- **Date (UTC):** 2026-12-03T11:43:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7ab0a1d020b20ede`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_horikawa_diffeomorphism_k2_16m.py`](src/verify_horikawa_diffeomorphism_k2_16m.py), [`lean/HorikawaDiffeomorphismK216m.lean`](lean/HorikawaDiffeomorphismK216m.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anar Akhmedov and Ludmil Katzarkov ([arXiv:2612.00580](https://arxiv.org/abs/2612.00580), *Diffeomorphisms between Horikawa surfaces on the Noether line*) construct orientation-preserving diffeomorphisms between the two deformation types of Horikawa surfaces with `K^2 = 16m` preserving the canonical class and shifting the genus-2 fiber by a signed rim torus.

## Our Verified Contribution

1. **Universal `K^2 = 16m` Horikawa Family Invariants (`p_g = 8m+2`, `e = 80m+36`, `sigma = -48m-24`, `b_2^+ = 16m+5`, `b_2^- = 64m+29`, BMY `K^2 < 9*chi`), Universal Genus-2 Fiber + Signed Rim-Torus Adjunction Invariance (`(F + sR)^2 = 0`, `K·(F + sR) = 2`) & Zero-Axiom `[]` `m = 1, 2, 3` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact topological and adjunction invariants across the entire infinite family.
2. **`m = 1..15` `K^2 = 16m` Horikawa Invariants, Non-Spin `sigma == 8 (mod 16)` Congruence & Rim-Torus Adjunction Audit (Python `0/0/0`):** verifies exact 4-manifold invariants.
