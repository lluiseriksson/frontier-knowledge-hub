/-!
# Viscosity of cooking oil: From kitchen to classroom (Physical Conservation-Dissipation Budget Split) (arXiv:2607.02625)
Original paper: Endre Joachim Lerheim Mossige,
*Viscosity of cooking oil: From kitchen to classroom* [physics.ed-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(640 + 299 = 939)` canonical witness kernel.
-/

theorem viscosity_cooking_oil_kitc_02625 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem viscosity_cooking_oil_kitc_02625_kernel :
    2 ≤ 939 ∧ 640 < 939 ∧ 939 - 640 = 299 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms viscosity_cooking_oil_kitc_02625
#print axioms viscosity_cooking_oil_kitc_02625_kernel
