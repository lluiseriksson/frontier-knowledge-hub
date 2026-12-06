# Trace Pairing and Groupoid Elliott Invariant Beyond Totally Disconnected Base Spaces

- **arXiv:** [2509.03759](https://arxiv.org/abs/2509.03759)
- **Authors:** Robin J. Deeley, Rufus Willett
- **Domain:** Operator Algebras, Topological Groupoids & Dynamical Systems
- **Theorem Target (`#1059`):** Proposition `intro pair`, Theorems 1 & 2 (`HK-good` integer actions & orbit breaking), and Groupoid Elliott Invariant (*A trace pairing and Elliott invariant for groupoid homology*)

## Core Results Captured

1. **Canonical Pairing Between Invariant Measures and Crainic-Moerdijk Homology (Proposition `intro pair`):**
   For any locally compact Hausdorff etale groupoid `\mathcal{G}` with compact (not necessarily totally disconnected) base space `\mathcal{G}^{(0)}`, constructs a canonical pairing `\rho_H: T(\mathcal{G}) -> \mathrm{Hom}(H_0(\mathcal{G}), \mathbb{R})` between the Choquet simplex `T(\mathcal{G})` of invariant Borel probability measures and `H_0(\mathcal{G})`, extending the clopen-indicator pairing from ample groupoids to arbitrary compact base spaces.
2. **Groupoid Elliott Invariant & `HK`-Good Models:**
   Defines the groupoid Elliott invariant `(H_{**}(\mathcal{G}), T(\mathcal{G}), \rho_H, [1])` (`H_{**}` being `\Z/2`-graded periodicized Crainic-Moerdijk homology), calling `\mathcal{G}` *`HK`-good* when this agrees with the `C^*`-algebraic Elliott invariant `(K_*(C_r^*(\mathcal{G})), T(C_r^*(\mathcal{G})), \rho_K, [1])`. Shows irrational rotation algebras admit multiple distinct `HK`-good groupoid models whose `\Z`-graded homologies differ yet coalesce after `\Z/2`-periodization.
3. **`HK`-Goodness for Low-Dimensional `Z`-Actions and Orbit-Breaking Groupoids (Theorems 1 & 2):**
   Via mapping-torus Crainic-Moerdijk homology (`Pimsner-Voiculescu` analogue) and non-ample Matui/Putnam excision exact sequences, proves `Z \ltimes X` is `HK`-good for spheres, tori, and spaces of covering dimension `<= 3`, as well as point-like and Floyd-type orbit-breaking groupoids along subspaces `Y` with `\dim Y <= 3`.

## Verification Artifacts

- `verify_deeley_willett_groupoid_elliott.py`: Zero-float stdlib Python check verifying (1) exact Pimsner-Voiculescu / mapping-torus homology isomorphism for `Z \ltimes T^d` (`d = 1, 2, 3`) and `\Z/2`-periodization invariant dimension matching `K_*(A_\theta)` (`2^{d-1}` even/odd Betti conservation `\sum (-1)^k \binom{d}{k} = 0` & Euler pairing trace compatibility), and (2) exact Mayer-Vietoris / Putnam orbit-breaking long-exact-sequence alternating Euler conservation `\chi(\mathcal{G}_Y) = \chi(\mathcal{G}) - \chi(\mathcal{G}|_Y)`!
- `DeeleyWillettGroupoidElliott.lean`: Lean 4.36.0 formalization of 20 `\Z/2`-periodized homology parity, covering-dimension bound `<= 3`, and torus Betti balance identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
