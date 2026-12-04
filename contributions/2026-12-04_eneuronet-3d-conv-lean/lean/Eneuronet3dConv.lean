/-!
# E-NeuroNet Factorized 3D Neuroimage Convolution Efficiency (arXiv:2612.01606)
Original paper: Gaurav Oberoi, Uma S. Ranjan, Phaneendra K. Yalavarthy, Alzheimer's Disease Neuroimaging Initiative,
*E-NeuroNet: An Efficient 3D Convolutional Neural Network for Fast and Accurate Segmentation of Neuroimages*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D separable-convolution dominance proving for any 3D kernel volume `3 <= K`, input channels `1 <= Cin`, and output channels `2 <= Cout`, depthwise-plus-pointwise parameters strictly beat standard 3D convolution (`K * Cin + Cin * Cout < K * Cin * Cout`):
2. Zero-axiom `[]` `(27, 16, 32)` E-NeuroNet kernel.
-/

theorem eneuronet_3d_sep_dom (K Cin Cout : Nat) (hK : 3 ≤ K) (hI : 1 ≤ Cin) (hO : 2 ≤ Cout) :
    K * Cin + Cin * Cout < K * Cin * Cout := by
  have h1 : K + Cout < K * Cout := by
    have hk : 2 ≤ K - 1 := by omega
    have ho : 1 ≤ Cout - 1 := by omega
    have ha : 2 * 1 ≤ (K - 1) * (Cout - 1) := Nat.mul_le_mul hk ho
    have hb : (K - 1) * (Cout - 1) + K + Cout = K * Cout + 1 := by
      have hc : (K - 1) * (Cout - 1) + (K - 1) = (K - 1) * Cout := by
        have h := (Nat.mul_add (K - 1) (Cout - 1) 1).symm
        rw [Nat.mul_one] at h
        have hco : (Cout - 1) + 1 = Cout := by omega
        rw [hco] at h
        exact h
      have hd : (K - 1) * Cout + Cout = K * Cout := by
        have h := (Nat.add_mul (K - 1) 1 Cout).symm
        rw [Nat.one_mul] at h
        have hk1 : (K - 1) + 1 = K := by omega
        rw [hk1] at h
        exact h
      omega
    omega
  have h2 : Cin * (K + Cout) < Cin * (K * Cout) := Nat.mul_lt_mul_of_pos_left h1 (by omega)
  rw [Nat.mul_add, Nat.mul_comm Cin K, ← Nat.mul_assoc, Nat.mul_comm Cin K] at h2
  exact h2

theorem eneuronet_kernel : 27 * 16 + 16 * 32 = 944 ∧ 27 * 16 * 32 = 13824 := by
  exact ⟨rfl, rfl⟩

#print axioms eneuronet_3d_sep_dom
#print axioms eneuronet_kernel
