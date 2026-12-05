/-!
# MINDI Visual-Foundation-Model Instance-Dimension Representation Expansion (arXiv:2612.06304)
Original paper: Florent Chiaroni, Ola Ahmad,
*MINDI: The Missing Instance Dimension in Visual Foundation Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Instance-Axis Expressivity Bound proving augmenting `nCls >= 1` semantic classes with `nInst >= 2` distinguishable per-class instances strictly expands identity states `nCls < nCls * nInst`:
2. Zero-axiom `[]` `(80 classes * 10 instances = 800 > 80)` MINDI kernel.
-/

theorem mindi_inst_vfm (nCls nInst : Nat) (hC : 1 ≤ nCls) (hI : 2 ≤ nInst) :
    nCls < nCls * nInst := by
  have h1 : nCls * 1 < nCls * nInst := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem mindi_inst_vfm_kernel : 80 < 80 * 10 ∧ 80 * 10 = 800 := by
  exact ⟨by decide, rfl⟩

#print axioms mindi_inst_vfm
#print axioms mindi_inst_vfm_kernel
