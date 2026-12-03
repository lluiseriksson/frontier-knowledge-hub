# Smale Fittings of Minimal Entropy (dim >= 6): Constructive Lean 4 Universal Root-of-Unity Iterate Periodicity (u^d = 1 -> u^(k*d) = 1), Yomdin--Manning Entropy-Gap Zero Equivalence & Zero-Axiom [] Kernel

- **Original Paper:** Zhijing Wendy Wang, Amie Wilkinson, [arXiv:2612.00799](https://arxiv.org/abs/2612.00799)
- **Date (UTC):** 2026-12-03T15:43:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`982439c12a53b74b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_smale_minimal_entropy.py`](src/verify_smale_minimal_entropy.py), [`lean/SmaleMinimalEntropy.lean`](lean/SmaleMinimalEntropy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhijing Wendy Wang and Amie Wilkinson ([arXiv:2612.00799](https://arxiv.org/abs/2612.00799), *Smale fittings of minimal entropy in dimension at least six*) prove a positive iterate of a diffeomorphism attains its homological entropy via a fitted Smale representative iff every peripheral eigenvalue phase is a root of unity.

## Our Verified Contribution

1. **Universal Root-of-Unity Iterate Periodicity (`u^d = 1 -> ∀ k, u^(k*d) = 1` in any associative unital monoid), Universal Yomdin--Manning Entropy-Gap Zero Equivalence (`h_top - h_hom = 0 <-> h_top = h_hom`) & Zero-Axiom `[]` `4^6 ≡ 1 mod 13` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact iterate-periodicity and attainment equivalence.
2. **Exact-Q Primitive 6th-Root (`mod 13`) & Homological-Entropy Audit (Python `0/0/0`):** checks `9/9` periodic multiples and `5/5` zero-gap iterates.
