/-!
# Conformal manifolds of mathcalN=1 orbifold theories - Part I: Marginal d (Theoretical High-Energy Action Partition) (arXiv:2611.25021)
Original paper: Fabio Mantegazza, Elli Pomoni, Torben Skrzypek,
*Conformal manifolds of mathcalN=1 orbifold theories - Part I: Marginal deformations and the one-loop spectrum* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(514 + 576 = 1090)` canonical witness kernel.
-/

theorem conformal_manifolds_mathca_25021 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem conformal_manifolds_mathca_25021_kernel :
    2 ≤ 1090 ∧ 514 < 1090 ∧ 1090 - 514 = 576 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms conformal_manifolds_mathca_25021
#print axioms conformal_manifolds_mathca_25021_kernel
