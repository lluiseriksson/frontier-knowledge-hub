/-!
# EVA-Reason Adaptive Neuroimaging Evidence-Acquisition Cost Savings (arXiv:2612.06066)
Original paper: Mohammad H. Abbasi, Gustavo Chau Loo Kung, Ehsan Adeli,
*EVA-Reason: Learning Adaptive Evidence Acquisition for Neuroimaging Reasoning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Selective-Modality Cost Savings proving acquiring `kAcq < mTot` diagnostic neuroimaging modalities at cost `c >= 1` per scan strictly lowers patient-exam expense `kAcq * c < mTot * c` by exact `(mTot - kAcq) * c`:
2. Zero-axiom `[]` `(2 * 120 + 3 * 120 = 5 * 120)` EVA-Reason kernel.
-/

theorem eva_neuro_reas (kAcq mTot c : Nat) (hK : kAcq < mTot) (hC : 1 ≤ c) :
    kAcq * c < mTot * c ∧ kAcq * c + (mTot - kAcq) * c = mTot * c := by
  have h1 : kAcq * c < mTot * c := Nat.mul_lt_mul_of_pos_right hK (by omega)
  have h2 : kAcq * c + (mTot - kAcq) * c = mTot * c := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  exact ⟨h1, h2⟩

theorem eva_neuro_reas_kernel : 2 * 120 < 5 * 120 ∧ 2 * 120 + (5 - 2) * 120 = 5 * 120 := by
  exact ⟨by decide, rfl⟩

#print axioms eva_neuro_reas
#print axioms eva_neuro_reas_kernel
