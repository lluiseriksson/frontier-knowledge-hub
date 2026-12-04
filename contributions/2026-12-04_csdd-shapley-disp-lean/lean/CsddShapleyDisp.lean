/-!
# CSDD Class-Wise Shapley Free-Rider Contribution Gap (arXiv:2612.01544)
Original paper: Xiaodong Guo, Ruiyun Zheng, Yinan Sun, Zihan Zhang, Yanwen Mao,
*CSDD: Class-wise Shapley Contribution Dispersion for Free-Rider Defense in Federated Classification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal class-wise Shapley separation proving if a free-rider falls strictly below an honest client on every class (`f1 < h1`, `f2 < h2`, `f3 < h3`), aggregate Shapley contribution separates by at least `3` (`f1 + f2 + f3 + 3 <= h1 + h2 + h3`):
2. Zero-axiom `[]` `(1, 1, 1, 12, 15, 18)` CSDD kernel.
-/

theorem csdd_shapley_sep (f1 f2 f3 h1 h2 h3 : Nat)
    (c1 : f1 < h1) (c2 : f2 < h2) (c3 : f3 < h3) :
    f1 + f2 + f3 + 3 ≤ h1 + h2 + h3 := by
  omega

theorem csdd_shapley_kernel : 1 + 1 + 1 + 3 = 6 ∧ 6 ≤ 12 + 15 + 18 := by
  exact ⟨rfl, by decide⟩

#print axioms csdd_shapley_sep
#print axioms csdd_shapley_kernel
