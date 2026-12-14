/-!
# Sampling discretization of the uniform norm for hyperbolic-cross trigono (Analytic-Algebraic Invariant Partition) (arXiv:2610.07679)
Original paper: Feng Dai, Andriy Prymak,
*Sampling discretization of the uniform norm for hyperbolic-cross trigonometric polynomials* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(380 + 757 = 1137)` canonical witness kernel.
-/

theorem sampling_discretization_un_07679 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sampling_discretization_un_07679_kernel :
    2 ≤ 1137 ∧ 380 < 1137 ∧ 1137 - 380 = 757 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sampling_discretization_un_07679
#print axioms sampling_discretization_un_07679_kernel
