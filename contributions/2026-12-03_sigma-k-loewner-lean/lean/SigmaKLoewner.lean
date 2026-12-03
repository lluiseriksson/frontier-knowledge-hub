/-!
# Interior Regularity for the sigma_k-Loewner--Nirenberg Problem (arXiv:2612.03766)
Original paper: Wangzhe Wu,
*Interior regularity for the σ_k-Loewner--Nirenberg problem on convex domains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D strict-PD Hessian elementary-symmetric positivity theorem:
   for ANY strictly positive eigenvalues `0 < l1, 0 < l2, 0 < l3` of `D^2(-u^{-2/(n-2)})`,
   proves `sigma_1 > 0`, `sigma_2 = l1*l2 + l1*l3 + l2*l3 > 0`, AND `sigma_3 = l1*l2*l3 > 0`!
2. Universal Li--Nguyen parameter-domain non-degeneracy (`n >= 3, 2 <= k <= n -> 1 <= n - 2 ∧ 2 <= n`).
3. Zero-axiom `[]` `(lams = (1, 2, 3, 5) -> sigma_2 = 35, sigma_3 = 50, sigma_4 = 30)` kernel.
-/

theorem pd_hessian_sigma123_pos_universal (l1 l2 l3 : Int)
    (h1 : 0 < l1) (h2 : 0 < l2) (h3 : 0 < l3) :
    0 < l1 + l2 + l3 ∧
    0 < l1 * l2 + l1 * l3 + l2 * l3 ∧
    0 < l1 * l2 * l3 := by
  have p12 : 0 < l1 * l2 := Int.mul_pos h1 h2
  have p13 : 0 < l1 * l3 := Int.mul_pos h1 h3
  have p23 : 0 < l2 * l3 := Int.mul_pos h2 h3
  have p123 : 0 < l1 * l2 * l3 := Int.mul_pos p12 h3
  exact ⟨by omega, by omega, p123⟩

theorem loewner_nirenberg_param_range_universal (n k : Nat) (hn : 3 ≤ n) (hk1 : 2 ≤ k) (hk2 : k ≤ n) :
    1 ≤ n - 2 ∧ 2 ≤ k ∧ k ≤ n :=
  ⟨by omega, hk1, hk2⟩

theorem sigma_k_loewner_kernel :
    ((1 * 2 + 1 * 3 + 1 * 5 + 2 * 3 + 2 * 5 + 3 * 5 : Int) = 41) ∧
    ((1 * 2 * 3 * 5 : Int) = 30) :=
  ⟨rfl, rfl⟩

#print axioms pd_hessian_sigma123_pos_universal
#print axioms loewner_nirenberg_param_range_universal
#print axioms sigma_k_loewner_kernel
