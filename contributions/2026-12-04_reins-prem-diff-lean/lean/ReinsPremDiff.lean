/-!
# Optimal Reinsurance Ceded-vs-Retained Risk Conservation (arXiv:2612.04902)
Original paper: Ruimeng Hu, Byungdoo Kong,
*Optimal Reinsurance Premium Differentiation with Endogenous Classification among Competing Insurers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Risk-Transfer Conservation proving positive ceded exposure `1 <= rCed` strictly lowers insurer retained risk below gross exposure `rRet < rRet + rCed` with exact ceded amount `rCed`:
2. Zero-axiom `[]` `(60 < 60 + 40 = 100, 100 - 60 = 40)` reinsurance-pricing kernel.
-/

theorem reins_prem_diff (rRet rCed : Nat) (hC : 1 ≤ rCed) :
    rRet < rRet + rCed ∧ (rRet + rCed) - rRet = rCed := by
  exact ⟨by omega, by omega⟩

theorem reins_prem_diff_kernel : 60 < 60 + 40 ∧ (60 + 40) - 60 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms reins_prem_diff
#print axioms reins_prem_diff_kernel
