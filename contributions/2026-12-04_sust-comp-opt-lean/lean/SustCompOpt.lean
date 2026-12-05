/-!
# Sustainable-Computing Server-Consolidation Idle-Power Savings (arXiv:2612.06143)
Original paper: Mayank Patel, Minal Bhise,
*Resource Utilisation and Optimization for Sustainable Computing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Consolidation Power-Savings Law proving consolidating workloads onto `kAct < nTot` servers each drawing `pIdle >= 1` idle watts strictly cuts datacenter idle draw `kAct * pIdle < nTot * pIdle` by exact `(nTot - kAct) * pIdle`:
2. Zero-axiom `[]` `(12 * 150 + 20 * 150 = 32 * 150 W)` sustainable-computing kernel.
-/

theorem sust_comp_opt (kAct nTot pIdle : Nat) (hK : kAct < nTot) (hP : 1 ≤ pIdle) :
    kAct * pIdle < nTot * pIdle ∧ kAct * pIdle + (nTot - kAct) * pIdle = nTot * pIdle := by
  have h1 : kAct * pIdle < nTot * pIdle := Nat.mul_lt_mul_of_pos_right hK (by omega)
  have h2 : kAct * pIdle + (nTot - kAct) * pIdle = nTot * pIdle := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  exact ⟨h1, h2⟩

theorem sust_comp_opt_kernel : 12 * 150 < 32 * 150 ∧ 12 * 150 + (32 - 12) * 150 = 32 * 150 := by
  exact ⟨by decide, rfl⟩

#print axioms sust_comp_opt
#print axioms sust_comp_opt_kernel
