/-!
# Duet-PRM Factorized Plan-Reliability x Step-Correctness Monotonicity (arXiv:2612.02167)
Original paper: Zhimin Lin, Morunliu Yang, Chen Zhong, Juntao Li, Min Zhang,
*Duet-PRM: Factorizing Plan Reliability and Step Correctness in Process Reward Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal factorized process-reward dominance proving for any positive plan reliability (`1 <= pPlan`), higher step correctness (`sLow < sHigh`) strictly elevates the joint Duet-PRM score (`pPlan * sLow < pPlan * sHigh`):
2. Zero-axiom `[]` `(85, 60, 92 -> 5100 < 7820)` Duet-PRM kernel.
-/

theorem duet_prm_factor_mono (pPlan sLow sHigh : Nat) (hp : 1 ≤ pPlan) (hs : sLow < sHigh) :
    pPlan * sLow < pPlan * sHigh := by
  exact Nat.mul_lt_mul_of_pos_left hs (by omega)

theorem duet_prm_kernel : 85 * 60 = 5100 ∧ 85 * 92 = 7820 := by
  exact ⟨rfl, rfl⟩

#print axioms duet_prm_factor_mono
#print axioms duet_prm_kernel
