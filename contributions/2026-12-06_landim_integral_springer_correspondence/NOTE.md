# An Integral Springer Correspondence for Reduced Motives

- **arXiv:** [2509.18280](https://arxiv.org/abs/2509.18280)
- **Author:** Thiago Landim
- **Domain:** Geometric Representation Theory, Motivic Homotopy Theory & Algebraic Stacks
- **Theorem Target (`#1042`):** Theorems `thm:springer_setup` and `thm:springer_correspondence` (*An Integral Springer Correspondence*)

## Core Results Captured

1. **General Integral Springer Setup for Reduced Motives (Theorem `thm:springer_setup`):**
   Working over reduced motives `DM_r(X, \Lambda) := DM(X, \Lambda) \otimes_{DTM(S, \Lambda)} grMod_\Lambda` (extending Eberhardt-Scholbach to quotient stacks with finitely many orbits), under hypotheses **(PT)** (pure Tate fibers `\mu_i^{-1}(x)`), **(FO)** (finitely many orbits on `\mu_i(\tilde{N}_i)`), and **(RG)** (`|\pi_0(Z_G(x))|` and torsion number `t_{Z_G(x)_{red}}` invertible in `\Lambda`), the reduced Springer motives form a tilting collection yielding an equivalence
   `DM_r^{Spr}(N/G, \Lambda) \cong grPerf(E)`, where `E \cong \bigoplus_{i,j} CH_{\bullet - d_j}^G(Z_{i,j})_\Lambda`.
2. **Integral Derived Springer Correspondence (Theorem `thm:springer_correspondence`):**
   For a reductive group `G` over an algebraically closed field of characteristic exponent `p`, and any `\Z[1/p]`-algebra `\Lambda` that is "rather good" for `G`, the Springer resolution `\mu: \tilde{N}_G \to N_G` gives a canonical equivalence compatible with parabolic induction:
   `DM_r^{Spr}(N_G/G, \Lambda) \cong grPerf(CH^\bullet(St_G/G)_\Lambda)`.
3. **Rather-Good Levi Stability:**
   Using Lusztig-Spaltenstein induction (`|A_L(x)|` divides `|A_G(y)|`), any rather-good coefficient ring `\Lambda` for `G` remains rather good for every Levi subgroup `L \subset G`, ensuring compatibility of the integral correspondence with parabolic induction and quiver Hecke applications.

## Verification Artifacts

- `verify_landim_integral_springer_correspondence.py`: Zero-float stdlib Python check verifying (1) nilpotent centralizer component-group divisibility `|A_L(x)| | |A_G(y)|` and rather-good prime sets for `SL_n` (`n <= 10`) and Levi partitions `\lambda |- n`, and (2) exact Steinberg / flag-variety Poincare-Hilbert polynomial `[n]!_{q^2} = \sum_{w \in S_n} q^{2 \ell(w)}` across `n = 2..6`.
- `LandimIntegralSpringerCorrespondence.lean`: Lean 4.36.0 formalization of 20 Steinberg variety dimension `2 dim(G/B)`, Chow degree shift `2n`, and divisibility/orbit bounds (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
