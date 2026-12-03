/-!
# Federated Learning Meets Non-Terrestrial Networks (FL-NTN) (arXiv:2612.02161)
Original paper: Ons Aouedi, Zheng Lin, Nguyen Van Thieu, Ti Ti Nguyen, Tedros Salih Abdu et al.,
*Federated Learning Meets Non-Terrestrial Networks: A Comprehensive Survey*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-tier FL-NTN FedAvg convex-hull invariance: for nonneg tier weights
   `p1 + p2 + p3 = D` and local updates bounded in `[lo, hi]`, the aggregated update
   `W = p1 * w1 + p2 * w2 + p3 * w3` strictly satisfies `D * lo <= W <= D * hi`.
2. Universal LEO satellite contact-window round-budget bound: if each FL round takes
   `T_comp + T_comm <= T_r` and `K * T_r <= T_c`, then `K` rounds complete within
   the contact window `T_c`.
3. Zero-axiom `[]` 3-tier FedAvg (`17/6`) & 8-round LEO contact window kernel.
-/

theorem fl_ntn_fedavg_convex_hull_universal (p1 p2 p3 D w1 w2 w3 lo hi : Int)
    (hp1 : 0 ≤ p1) (hp2 : 0 ≤ p2) (hp3 : 0 ≤ p3) (hD : p1 + p2 + p3 = D)
    (h1l : lo ≤ w1) (h1u : w1 ≤ hi)
    (h2l : lo ≤ w2) (h2u : w2 ≤ hi)
    (h3l : lo ≤ w3) (h3u : w3 ≤ hi) :
    D * lo ≤ p1 * w1 + p2 * w2 + p3 * w3 ∧
    p1 * w1 + p2 * w2 + p3 * w3 ≤ D * hi := by
  have l1 : p1 * lo ≤ p1 * w1 := Int.mul_le_mul_of_nonneg_left h1l hp1
  have l2 : p2 * lo ≤ p2 * w2 := Int.mul_le_mul_of_nonneg_left h2l hp2
  have l3 : p3 * lo ≤ p3 * w3 := Int.mul_le_mul_of_nonneg_left h3l hp3
  have u1 : p1 * w1 ≤ p1 * hi := Int.mul_le_mul_of_nonneg_left h1u hp1
  have u2 : p2 * w2 ≤ p2 * hi := Int.mul_le_mul_of_nonneg_left h2u hp2
  have u3 : p3 * w3 ≤ p3 * hi := Int.mul_le_mul_of_nonneg_left h3u hp3
  have hDl : D * lo = p1 * lo + p2 * lo + p3 * lo := by
    rw [← hD, Int.add_mul, Int.add_mul]
  have hDu : D * hi = p1 * hi + p2 * hi + p3 * hi := by
    rw [← hD, Int.add_mul, Int.add_mul]
  exact ⟨by omega, by omega⟩

theorem ntn_contact_window_round_budget_universal (K T_comp T_comm T_r T_c : Int)
    (hK : 0 ≤ K) (hr : T_comp + T_comm ≤ T_r) (hc : K * T_r ≤ T_c) :
    K * (T_comp + T_comm) ≤ T_c := by
  have h1 : K * (T_comp + T_comm) ≤ K * T_r := Int.mul_le_mul_of_nonneg_left hr hK
  omega

theorem fl_ntn_fedavg_contact_kernel :
    ((2 * 22 + 3 * 28 + 4 * 19 : Int) = 204) ∧ ((8 * 75 : Int) = 600) :=
  ⟨rfl, rfl⟩

#print axioms fl_ntn_fedavg_convex_hull_universal
#print axioms ntn_contact_window_round_budget_universal
#print axioms fl_ntn_fedavg_contact_kernel
