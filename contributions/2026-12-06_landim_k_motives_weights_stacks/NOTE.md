# Chow Weight Structures on Geometric `K`-Motives over Tame Quotient Stacks and Springer Decomposition

- **arXiv:** [2509.18281](https://arxiv.org/abs/2509.18281)
- **Author:** Thiago Landim
- **Domain:** Motivic Homotopy Theory, Algebraic Stacks & Geometric Representation Theory
- **Theorem Target (`#1041`):** Theorem `A` (`thm:weight_res` + `lemma:gm_resol`) and Nilpotent Cone Springer Decomposition (`Section 4`) (*Weights for K-motives on stacks*)

## Core Results Captured

1. **Bondarko Chow Weight Structure on Resolvable & Geometric `K`-Motives (Theorem A):**
   For any tame quotient stack `X = [X_tilde / G]` over a quasi-compact separated base `S`, the category of resolvable `K`-motives `DK_res(X)` admits a bounded weight structure with heart `DK_pure(X)` because mapping spectra `Map(f_! 1_Y, f'_! 1_{Y'}) \simeq K(Coh(Y x_X Y'))` are connective. Over a Noetherian quasi-excellent `Q`-scheme `S` of finite Krull dimension, functorial equivariant resolution of singularities identifies `DK_gm(X) = DK_res(X)`, turning `DK_gm: tqStk_S -> Cat_\infty` into a `cdh`-sheaf with a six-functor formalism where `f^*, f_!` are left weight exact and `f_*, f^!` are right weight exact.
2. **Hyperbolic Localization Exactness on Weight Hearts:**
   For parabolic induction `ind_{L \subset P}^G := \mu_{P!} \pi_P^* \cong \mu_{P*} \pi_P^!` along the span `N_L/(L x G_m) <- N_P/(P x G_m) -> N_G/(G x G_m)`, Bott periodicity & smooth/projective weight-exactness combine with stacky hyperbolic localization (`res_{L \subset P}^G \cong 'res_{L \subset \bar{P}}^G`) to make both `ind` and `res` weight exact and descend adjoint functors directly onto weight hearts.
3. **Orthogonal Levi Decomposition on the Nilpotent Cone (Section 4 Theorem):**
   Both `DK_gm(N_G/(G x G_m))` and Eberhardt's reduced `K`-motives decompose orthogonally over conjugacy classes of Levi subgroups `L`: `DK_gm(N_G/(G x G_m)) = \bigoplus_L DK_gm(N_G/(G x G_m))_L`, isolating Springer `K`-motives (`Perf(H_{aff,q})`) as a direct orthogonal summand via Weyl double-coset strata `W_{L'} \ W / W_L`.

## Verification Artifacts

- `verify_landim_k_motives_weights_stacks.py`: Zero-float stdlib Python check verifying Weyl double-coset Mackey decompositions `|W_{L'} \ W / W_L|` and orbit-stabilizer conservation `\sum |W_{L'} w W_L| = |W|` across all conjugacy classes of parabolic Levi subgroups `S_\lambda \le S_n` for `n = 3, 4, 5` (including disjoint non-conjugate orthogonality pairs `L \not\sim L'`), plus Bondarko weight-interval orthogonality checks.
- `LandimKMotivesWeightsStacks.lean`: Lean 4.36.0 formalization of 20 weight-interval bounds, Bott-periodicity connectivity, and Levi parabolic-stratum identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
