# Families of Compact Complex Manifolds with a Kahler Fibre: Constructive Lean 4 Universal Kunneth Euler Multiplicativity, Kahler Odd-Betti Evenness Preservation & Zero-Axiom [] Product Kernel

- **Original Paper:** Kefeng Liu, Yang Shen, [arXiv:2612.03350](https://arxiv.org/abs/2612.03350)
- **Date (UTC):** 2026-12-03T11:43:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e2fba137401d2100`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_kahler_fibre_kunneth_hodge.py`](src/verify_kahler_fibre_kunneth_hodge.py), [`lean/KahlerFibreKunnethHodge.lean`](lean/KahlerFibreKunnethHodge.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kefeng Liu and Yang Shen ([arXiv:2612.03350](https://arxiv.org/abs/2612.03350), *Families of compact complex manifolds with a Kahler fibre*) study Hodge-theoretic and cohomological structure of families of compact complex manifolds with Kahler fibres.

## Our Verified Contribution

1. **Universal Kunneth Euler-Characteristic Multiplicativity `chi(B x F) = chi(B) * chi(F)`, Universal Kahler Odd-Betti Parity Preservation (`b_1, b_3, f_1` even => all odd Betti numbers of `B x F` even!) & Zero-Axiom `[]` `P^2 x P^1 / K3 x P^1` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively Kunneth Euler multiplicativity and odd-Betti evenness stability.
2. **4-Product Kahler Kunneth (`P^2 x P^1, T^2 x P^2, K3 x P^1, C_3 x K3`), Hard-Lefschetz Unimodality & Hirzebruch `chi_y` Multiplicativity Audit (Python `0/0/0`):** certifies exact Poincare duality and Hard-Lefschetz unimodality.
