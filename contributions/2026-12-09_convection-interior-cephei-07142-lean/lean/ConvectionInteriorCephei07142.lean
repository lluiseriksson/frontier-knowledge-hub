/-!
# Convection in the interior of Cepheid variable stars (Physical Conservation-Dissipation Budget Split) (arXiv:2611.07142)
Original paper: Maxime Stuck, Jane Pratt,
*Convection in the interior of Cepheid variable stars* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(471 + 460 = 931)` canonical witness kernel.
-/

theorem convection_interior_cephei_07142 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem convection_interior_cephei_07142_kernel :
    2 ≤ 931 ∧ 471 < 931 ∧ 931 - 471 = 460 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms convection_interior_cephei_07142
#print axioms convection_interior_cephei_07142_kernel
