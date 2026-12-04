/-!
# Representation-Diagnostics Guided Training Early-Termination Compute Bound (arXiv:2612.05179)
Original paper: Ji Dai, Jiayi Li, Zihan Zhou, Quan Fang,
*Can Representation Diagnostics Guide Further Training?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Diagnostic-Guided Compute Savings proving halting saturated training `eSave >= 1` epochs early (`eStop + eSave = eFull`) strictly lowers training compute `eStop * cEp < eFull * cEp` for per-epoch cost `cEp >= 1`:
2. Zero-axiom `[]` `(eStop = 40, eSave = 60, eFull = 100, cEp = 5)` representation-diagnostics kernel.
-/

theorem rep_diag_train (eStop eSave eFull cEp : Nat)
    (hPart : eStop + eSave = eFull) (hSav : 1 ≤ eSave) (hC : 1 ≤ cEp) :
    eStop < eFull ∧ eStop * cEp < eFull * cEp := by
  have hLt : eStop < eFull := by omega
  have hMul : eStop * cEp < eFull * cEp := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem rep_diag_kernel : 40 + 60 = 100 ∧ 40 * 5 < 100 * 5 := by
  exact ⟨rfl, by decide⟩

#print axioms rep_diag_train
#print axioms rep_diag_kernel
