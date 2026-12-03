# Classification of Spherical Nilcones: Constructive Lean 4 Exact Borel-Dimension Non-Sphericity Barriers for Classical Adjoint Nilcones (A_n, B_n, C_n, D_n) & Sym^3(C^{n+1})

- **Original Paper:** Eric Yen-Yo Chen, [arXiv:2612.01908](https://arxiv.org/abs/2612.01908)
- **Date (UTC):** 2026-12-03T03:40:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5627febe41522c08`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_spherical_nilcones.py`](src/verify_spherical_nilcones.py), [`lean/SphericalNilcones.lean`](lean/SphericalNilcones.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eric Yen-Yo Chen ([arXiv:2612.01908](https://arxiv.org/abs/2612.01908), *Classification of spherical nilcones*) classifies irreducible representations `V` of semisimple groups `G'` over `C` for which the nilcone `N(V)` is a spherical `G`-variety under `G = G' * G_m`, motivated by automorphic period computations in relative Langlands duality.

## Our Verified Contribution

1. **Complete Classical Borel-Dimension Sphericity Barriers for Adjoint & `Sym^3` Nilcones (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively for ALL ranks `n >= 1`: (a) **Type `A_n` (`SL_{n+1} * G_m`) adjoint nilcone barrier:** `dim N(sl_{n+1}) = n(n+1) <= (n+1)(n+2)/2 = dim B_G` **iff `n <= 2`** (exclusively `sl_2` and `sl_3`, unconditionally ruling out adjoint sphericity for every `n >= 3`!); (b) **Type `B_n / C_n` adjoint nilcone barrier:** `2 n^2 <= n^2 + n + 1` **iff `n = 1`**; (c) **Type `D_n` (`n >= 3`) unconditional non-sphericity:** `dim B_G = n^2 + 1 < 2 n(n-1) = dim N(so_{2n})` for EVERY `n >= 3`; and (d) **Type `A_n` `Sym^3(C^{n+1})` nilcone barrier:** `C(n+3, 3) - 1 <= dim B_G` **iff `n = 1`** (binary cubics, `dim = 3 = dim B_G`, strictly failing for EVERY `n >= 2`!).
2. **Exact Classical Borel-Dimension & Representation Audit (Python `0/0/0`):** Audits Types `A_n, B_n, C_n, D_n` for `n = 1..24` plus exact `Sym^2` (`== dim B_G`), `Lambda^2` (`< dim B_G`), and `Sym^3` nilcone dimension tables.
