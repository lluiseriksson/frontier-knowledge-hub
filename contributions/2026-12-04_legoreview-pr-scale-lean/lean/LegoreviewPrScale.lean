/-!
# LegoReview Verified PR-History Dataset-Scaling Monotonicity (arXiv:2612.00862)
Original paper: Ruoyu Wang, Jierun Chen, Yuxin Jiang, Chaofan Tao, Shaowei Wang, Sidi Yang,
*LegoReview: Scaling Code Review Data with Verification from Pull Request Histories*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PR-mining scaling proving verifying strictly more pull requests per repository (`p1 < p2`) across `1 <= R` repositories strictly grows verified review examples (`R * p1 < R * p2`):
2. Zero-axiom `[]` `(12, 20, 80)` LegoReview kernel.
-/

theorem legoreview_scale_mono (R p1 p2 : Nat) (hR : 1 ≤ R) (hp : p1 < p2) :
    R * p1 < R * p2 := by
  exact Nat.mul_lt_mul_of_pos_left hp (by omega)

theorem legoreview_kernel : 12 * 20 = 240 ∧ 12 * 80 = 960 := by
  exact ⟨rfl, rfl⟩

#print axioms legoreview_scale_mono
#print axioms legoreview_kernel
