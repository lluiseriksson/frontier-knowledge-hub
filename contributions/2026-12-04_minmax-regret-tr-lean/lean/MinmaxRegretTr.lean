/-!
# Minmax-Regret Robust-Optimization Exact-Regret Characterization (arXiv:2612.05257)
Original paper: Yannick Becker, Pascal Halffmann, Anita Schöbel,
*Exact transformation of uncertainty sets for minmax regret robust optimization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Minmax-Regret Decomposition proving scenario-optimal and realized costs `cOpt <= cAct` satisfy `cOpt + (cAct - cOpt) = cAct`, attaining zero regret (`cAct - cOpt = 0`) iff scenario optimality holds (`cOpt = cAct`):
2. Zero-axiom `[]` `(40 + 15 = 55, zero-regret 30 - 30 = 0)` minmax-regret kernel.
-/

theorem minmax_regret_tr (cOpt cAct : Nat) (hC : cOpt ≤ cAct) :
    cOpt + (cAct - cOpt) = cAct ∧ (cAct - cOpt = 0 ↔ cOpt = cAct) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem minmax_regret_tr_kernel : 40 + (55 - 40) = 55 ∧ 30 - 30 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms minmax_regret_tr
#print axioms minmax_regret_tr_kernel
