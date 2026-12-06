# Classification, Formality Thresholds, and `K`-Theory of DGAs with Polynomial Homology

- **arXiv:** [2509.14015](https://arxiv.org/abs/2509.14015)
- **Authors:** Haldun Ozgur Bayindir, Markus Land
- **Domain:** Homotopical Algebra, Algebraic K-Theory & Ring Spectra
- **Theorem Target (`#1048`):** Theorems `ThmA`, `ThmB`, `ThmC`, `ThmD` and Corollaries `CorE`, `CorF`, `CorG` (*Towards the classification of DGAs with polynomial homology*)

## Core Results Captured

1. **Topological Formality Bound (`2p - 2`) (Theorems `ThmA`, `ThmB`):**
   Every `Z`-DGA `A` with polynomial homology `F_p[x_n]` is topologically formal once `n >= 2p - 2` (equivalently, exterior-homology DGAs `\Lambda_{F_p}[x_n]` are topologically formal for `n < -(2p - 2)`). In even degrees `2n`, `A` is topologically formal iff `\tau_{\le 2p-4} A` is topologically formal iff there exists a ring-spectrum map `F_p -> A`.
2. **Infinitely Many Non-Quasi-Isomorphic DGAs & Sharp Root Adjunction (Theorem `ThmC`, Corollary `CorE`):**
   Iterated quotient DGAs `S_{2n}^m := S_{2n-2}^m // x_{2n-2}` (`S_2^m = Z // m`) with adjoined `l`-th roots `S_{2nl}^m[\sqrt[l]{x_{2nl}}]` produce infinitely many pairwise non-quasi-isomorphic DGAs with homology `(Z/m)[x_{2n}]`; over `F_p`, they are topologically formal precisely for `l >= (p - 1)/n` (yielding infinitely many exotic DG-enhancements `Mod(F_{2n}^p(l))` of `Ho(Mod(F_p[x_{2n}^{+-1}]))`).
3. **Prime DG-Fields & Algebraic `K`-Theory of `Z[x]/px` (Corollaries `CorF`, `CorG`):**
   Classifies prime DG-division rings `{Q, F_p, F_{2n}^p}` (`n > 0`) and computes `K_n(Z[x]/px) = K_n(Z) \oplus W_{n/2}(F_p)` (`n` even) and `K_n(Z)` (`n` odd) via Land-Tamme pullback squares.

## Verification Artifacts

- `verify_bayindir_land_dgas_poly_homology.py`: Zero-float stdlib Python check verifying (1) exact formality threshold `2k >= 2p - 2` and sharp root-adjunction bound `l >= ceil((p - 1)/k)` across primes `p in {2, 3, 5, 7, 11, 13}`, and (2) exact big Witt vector `W_r(F_p)` ghost-map arithmetic and `K_n(Z[x]/px)` bigraded parity decomposition matching `CorG`.
- `BayindirLandDgasPolyHomology.lean`: Lean 4.36.0 formalization of 20 formality degree threshold `2p - 2`, root-adjunction inequality `k * l + 1 >= p`, and Witt index `n = 2 * r` identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
