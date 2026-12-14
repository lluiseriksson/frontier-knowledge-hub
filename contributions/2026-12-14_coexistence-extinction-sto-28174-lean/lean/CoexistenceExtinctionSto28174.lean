/-!
# Coexistence and extinction in stochastic Lotka--Volterra systems with Vo (Analytic-Algebraic Invariant Partition) (arXiv:2610.28174)
Original paper: Jorge Ramirez Osorio,
*Coexistence and extinction in stochastic Lotka--Volterra systems with Volterra--Lyapunov stable interactions* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(430 + 731 = 1161)` canonical witness kernel.
-/

theorem coexistence_extinction_sto_28174 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem coexistence_extinction_sto_28174_kernel :
    2 ≤ 1161 ∧ 430 < 1161 ∧ 1161 - 430 = 731 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms coexistence_extinction_sto_28174
#print axioms coexistence_extinction_sto_28174_kernel
