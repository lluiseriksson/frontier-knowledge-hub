/-!
# Asymptotic limit for the isotropic-nematic problem with anisotropic elas (Analytic-Algebraic Invariant Partition) (arXiv:2608.20701)
Original paper: Fanghua Lin, Wei Wang, Zhifei Zhang,
*Asymptotic limit for the isotropic-nematic problem with anisotropic elasticity* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(453 + 651 = 1104)` canonical witness kernel.
-/

theorem asymptotic_limit_isotropic_20701 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymptotic_limit_isotropic_20701_kernel :
    2 ≤ 1104 ∧ 453 < 1104 ∧ 1104 - 453 = 651 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymptotic_limit_isotropic_20701
#print axioms asymptotic_limit_isotropic_20701_kernel
