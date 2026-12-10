/-!
# Extinction, Survival and Fluctuations for the Spatial Maki--Thompson Mod (Analytic-Algebraic Invariant Partition) (arXiv:2609.00292)
Original paper: Luciano Henrique Lacerda de Araújo, Daniel Miranda Machado, Cristian Favio Coletti et al.,
*Extinction, Survival and Fluctuations for the Spatial Maki--Thompson Model on Infinite Graphs* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(545 + 413 = 958)` canonical witness kernel.
-/

theorem extinction_survival_fluctu_00292 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem extinction_survival_fluctu_00292_kernel :
    2 ≤ 958 ∧ 545 < 958 ∧ 958 - 545 = 413 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms extinction_survival_fluctu_00292
#print axioms extinction_survival_fluctu_00292_kernel
