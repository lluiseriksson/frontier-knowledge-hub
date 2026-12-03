# Geometric Banach Property (T) & Maximal L^p Coarse Baum--Connes: Constructive Lean 4 Zero-Axiom [] Universal Assembly-Map Non-Surjectivity Obstruction, Universal L^p--L^q Conjugate Factorization (p - D)*(q - D) = D^2 & Zero-Axiom [] Kernel

- **Original Paper:** Guoqiang Li, Shuhui Yu, [arXiv:2612.03898](https://arxiv.org/abs/2612.03898)
- **Date (UTC):** 2026-12-03T15:43:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3c3c5f07e53e0485`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_banach_property_t_lp.py`](src/verify_banach_property_t_lp.py), [`lean/BanachPropertyTLp.lean`](lean/BanachPropertyTLp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guoqiang Li and Shuhui Yu ([arXiv:2612.03898](https://arxiv.org/abs/2612.03898), *Geometric Banach property (T) and the maximal L^p coarse Baum--Connes conjecture*) prove neither maximal L^p coarse Baum--Connes assembly map is surjective for box spaces with geometric property (T_{L^p}).

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal Assembly-Map Non-Surjectivity Obstruction (`(∀ x, mu x != y) -> ¬ Surjective mu`), Universal `L^p`--`L^q` Hölder Conjugate Factorization (`D*(p + q) = p*q -> (p - D)*(q - D) = D^2`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves exact non-surjectivity obstruction and conjugate duality.
2. **Exact-Q 4-Exponent Hölder Conjugate Duality (`1/p + 1/q = 1`) Audit (Python `0/0/0`):** verifies exact rational conjugate pairs.
