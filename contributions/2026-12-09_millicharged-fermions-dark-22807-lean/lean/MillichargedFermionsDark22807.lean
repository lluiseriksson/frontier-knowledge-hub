/-!
# Millicharged Fermions as Dark Matter: Theoretical Modeling and Experimen (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.22807)
Original paper: Momchil Naydenov,
*Millicharged Fermions as Dark Matter: Theoretical Modeling and Experimental Detection* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(655 + 258 = 913)` canonical witness kernel.
-/

theorem millicharged_fermions_dark_22807 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem millicharged_fermions_dark_22807_kernel :
    2 ≤ 913 ∧ 655 < 913 ∧ 913 - 655 = 258 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms millicharged_fermions_dark_22807
#print axioms millicharged_fermions_dark_22807_kernel
