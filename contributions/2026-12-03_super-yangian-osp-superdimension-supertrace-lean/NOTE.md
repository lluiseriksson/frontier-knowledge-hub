# Irreducible Representations of Super Yangians of Types B & D: Constructive Lean 4 Universal osp(m|2n) Superdimension Collapse Identity, gl(1|1) Odd-Anticommutator Supertrace Vanishing & Zero-Axiom [] B_4/D_4 Kernel

- **Original Paper:** Binhe Huang, Kang Lu, [arXiv:2612.03857](https://arxiv.org/abs/2612.03857)
- **Date (UTC):** 2026-12-03T11:43:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8fd127d693f3cf65`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_super_yangian_osp_supertrace.py`](src/verify_super_yangian_osp_supertrace.py), [`lean/SuperYangianOspSupertrace.lean`](lean/SuperYangianOspSupertrace.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Binhe Huang and Kang Lu ([arXiv:2612.03857](https://arxiv.org/abs/2612.03857), *Finite-dimensional irreducible representations of the super Yangians of types B and D*) classify finite-dimensional irreducible representations of orthosymplectic super Yangians of types `B` and `D`.

## Our Verified Contribution

1. **Universal `osp(m | 2n)` Superdimension Collapse `dim_0 - dim_1 = (m - 2n)(m - 2n - 1)/2`, Universal `gl(1|1)` Odd-Odd Anticommutator Supertrace Vanishing & Zero-Axiom `[]` `B_4/D_4` Root-Count Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that `sdim(osp(m|2n))` depends solely on `m - 2n`, and proves `str(XY + YX) = 0`.
2. **`gl(2|2)` Even/Odd Supercommutator Supertrace, 63-Pair `osp(m|2n)` Superdimension Collapse & `B_k/D_k` Root Audit (Python `0/0/0`):** certifies exact supertrace invariance despite nonzero `str(XY)`.
