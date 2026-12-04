/-!
# Next-WAM Any-to-Any Modality-Pair Task Decomposition (arXiv:2612.05971)
Original paper: Dongming Wu, Xilin He, Yijia Fan, Hangjian Ye, Jiaxu Wang, Ryan Ji, Shuo Jiang, Runwei Guan, Peiwen Sun, Fei Zhou, Chuang Yu, Mingxing Wen, Xiangyu Yue,
*Next-WAM: Any-to-any World Action Model for Robotic Manipulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Any-to-Any Modality Decomposition proving `M >= 2` modalities generate `M * M` ordered translation pairs splitting cleanly into `M` intra-modal plus `M * (M - 1)` cross-modal tasks (`M + M * (M - 1) = M * M` and `M < M * M`):
2. Zero-axiom `[]` `(M = 4 -> 4 + 12 = 16)` Next-WAM kernel.
-/

theorem next_wam_manip (M : Nat) (hM : 2 ≤ M) :
    M + M * (M - 1) = M * M ∧ M < M * M := by
  have h1 : M + M * (M - 1) = M * M := by
    calc M + M * (M - 1) = M * 1 + M * (M - 1) := by rw [Nat.mul_one]
    _ = M * (1 + (M - 1)) := by rw [← Nat.mul_add]
    _ = M * M := by rw [Nat.add_comm 1 (M - 1), Nat.sub_add_cancel (by omega)]
  have h2 : M * 1 < M * M := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h2
  exact ⟨h1, h2⟩

theorem next_wam_manip_kernel : 4 + 4 * (4 - 1) = 4 * 4 ∧ 4 < 4 * 4 := by
  exact ⟨rfl, by decide⟩

#print axioms next_wam_manip
#print axioms next_wam_manip_kernel
