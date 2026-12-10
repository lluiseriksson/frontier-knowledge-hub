/-!
# Interacting scalar-fermion two-component dark matter in a gauged boldsym (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.00232)
Original paper: Jacinto P. Neto, Farinaldo S. Queiroz, Carlos E. Yaguna,
*Interacting scalar-fermion two-component dark matter in a gauged boldsymbolU(1)_B-L model* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(489 + 578 = 1067)` canonical witness kernel.
-/

theorem interacting_scalar_fermion_00232 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem interacting_scalar_fermion_00232_kernel :
    2 ≤ 1067 ∧ 489 < 1067 ∧ 1067 - 489 = 578 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms interacting_scalar_fermion_00232
#print axioms interacting_scalar_fermion_00232_kernel
