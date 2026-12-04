/-!
# Drift-Monitor Selective Model-Cascade Cost-Savings Identity (arXiv:2612.06122)
Original paper: William Bird,
*Drift Monitor: Calling a Smarter Model Only When a Cheaper Agent Drifts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Selective-Escalation Savings proving escalating to the expensive model (`cBig > cSmall`) solely on `kDrift < N` drifted queries strictly lowers inference spend `kDrift * cBig + (N - kDrift) * cSmall < N * cBig` by exact savings `(N - kDrift) * (cBig - cSmall)`:
2. Zero-axiom `[]` `(15*20 + 85*2 = 470 < 2000 = 100*20, saved = 1530)` Drift-Monitor kernel.
-/

theorem drift_mon_casc (N kDrift cSmall cBig : Nat)
    (hK : kDrift < N) (hC : cSmall < cBig) :
    kDrift * cBig + (N - kDrift) * cSmall < N * cBig ∧
    (kDrift * cBig + (N - kDrift) * cSmall) + (N - kDrift) * (cBig - cSmall) = N * cBig := by
  have h1 : (N - kDrift) * cSmall < (N - kDrift) * cBig :=
    Nat.mul_lt_mul_of_pos_left hC (by omega)
  have hTot : kDrift * cBig + (N - kDrift) * cBig = N * cBig := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  have hSave : (N - kDrift) * cSmall + (N - kDrift) * (cBig - cSmall) = (N - kDrift) * cBig := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hC)]
  exact ⟨by omega, by omega⟩

theorem drift_mon_casc_kernel :
    15 * 20 + (100 - 15) * 2 < 100 * 20 ∧
    (15 * 20 + (100 - 15) * 2) + (100 - 15) * (20 - 2) = 100 * 20 := by
  exact ⟨by decide, rfl⟩

#print axioms drift_mon_casc
#print axioms drift_mon_casc_kernel
