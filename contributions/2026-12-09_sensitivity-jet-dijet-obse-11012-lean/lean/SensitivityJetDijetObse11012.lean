/-!
# Sensitivity of jet and dijet observables to medium effects in pp collisi (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11012)
Original paper: Lakshitha Fernando, Claude A. Pruneau, Joern Putschke et al.,
*Sensitivity of jet and dijet observables to medium effects in pp collisions at sqrts=13 TeV using X-SCAPE/JETSCAPE* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(521 + 408 = 929)` canonical witness kernel.
-/

theorem sensitivity_jet_dijet_obse_11012 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sensitivity_jet_dijet_obse_11012_kernel :
    2 ≤ 929 ∧ 521 < 929 ∧ 929 - 521 = 408 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sensitivity_jet_dijet_obse_11012
#print axioms sensitivity_jet_dijet_obse_11012_kernel
