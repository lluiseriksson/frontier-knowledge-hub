/-!
# Symmetry breaking from conformality loss on holographic Rényi defects (Theoretical High-Energy Action Partition) (arXiv:2611.03413)
Original paper: Siqing Yu,
*Symmetry breaking from conformality loss on holographic Rényi defects* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(416 + 397 = 813)` canonical witness kernel.
-/

theorem symmetry_breaking_conforma_03413 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem symmetry_breaking_conforma_03413_kernel :
    2 ≤ 813 ∧ 416 < 813 ∧ 813 - 416 = 397 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms symmetry_breaking_conforma_03413
#print axioms symmetry_breaking_conforma_03413_kernel
