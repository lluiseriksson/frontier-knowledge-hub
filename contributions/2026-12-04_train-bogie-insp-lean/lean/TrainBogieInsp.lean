/-!
# Robotic Train-Bogie 3D-Cluster Inspection Viewpoint-Coverage Step Law (arXiv:2612.02379)
Original paper: Nobuaki Aoki, Ryo Sakai,
*Image Robotic Auto-photographing System for Remote Visual Train Bogie Inspection: A Multi-Environment Gaze-Speed and 3D Clustering Approach*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D-cluster viewpoint scaling proving adding one bogie inspection cluster of `1 <= m` camera viewpoints strictly increases total inspection photographs (`K * m < (K + 1) * m`) by exact step `m`:
2. Zero-axiom `[]` `(K=14, m=6 -> 84 -> 90)` bogie-inspection kernel.
-/

theorem train_bogie_view_step (K m : Nat) (hm : 1 ≤ m) :
    (K + 1) * m = K * m + m ∧ K * m < (K + 1) * m := by
  rw [Nat.add_mul, Nat.one_mul]
  exact ⟨rfl, by omega⟩

theorem train_bogie_kernel : (14 + 1) * 6 = 14 * 6 + 6 := by
  rfl

#print axioms train_bogie_view_step
#print axioms train_bogie_kernel
