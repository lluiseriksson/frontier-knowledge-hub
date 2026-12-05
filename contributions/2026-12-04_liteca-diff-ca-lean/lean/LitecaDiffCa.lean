/-!
# LiteCa Diffusion Feature-Caching Trajectory Compute-Savings Identity (arXiv:2612.06318)
Original paper: Mian-Heng Shan, Cheng-De Fan, Cheng-Yu Yang, Cheng-Kuan Lin, Yu-Chee Tseng, Yu-Lun Liu,
*LiteCa: Memory-Efficient Feature Caching for Diffusion Acceleration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Diffusion-Cache Acceleration proving computing full features on `kComp < T` steps and reusing cached activations (`cCa < cFl`) on `T - kComp` steps strictly lowers total denoising cost `kComp * cFl + (T - kComp) * cCa < T * cFl`:
2. Zero-axiom `[]` `(15*20 + 35*2 = 370 < 1000 = 50*20, saved = 630)` LiteCa kernel.
-/

theorem liteca_diff_ca (T kComp cCa cFl : Nat) (hK : kComp < T) (hC : cCa < cFl) :
    kComp * cFl + (T - kComp) * cCa < T * cFl ∧
    (kComp * cFl + (T - kComp) * cCa) + (T - kComp) * (cFl - cCa) = T * cFl := by
  have h1 : (T - kComp) * cCa < (T - kComp) * cFl :=
    Nat.mul_lt_mul_of_pos_left hC (by omega)
  have hTot : kComp * cFl + (T - kComp) * cFl = T * cFl := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  have hSave : (T - kComp) * cCa + (T - kComp) * (cFl - cCa) = (T - kComp) * cFl := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hC)]
  exact ⟨by omega, by omega⟩

theorem liteca_diff_ca_kernel :
    15 * 20 + (50 - 15) * 2 < 50 * 20 ∧
    (15 * 20 + (50 - 15) * 2) + (50 - 15) * (20 - 2) = 50 * 20 := by
  exact ⟨by decide, rfl⟩

#print axioms liteca_diff_ca
#print axioms liteca_diff_ca_kernel
