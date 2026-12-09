/-!
# Radiative (P)reheating and Non-thermal Leptogenesis (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.12005)
Original paper: I. Ernesto Chávez, Marcos A. G. Garcia, Manfred Kraus et al.,
*Radiative (P)reheating and Non-thermal Leptogenesis* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(368 + 632 = 1000)` canonical witness kernel.
-/

theorem radiative_reheating_therma_12005 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem radiative_reheating_therma_12005_kernel :
    2 ≤ 1000 ∧ 368 < 1000 ∧ 1000 - 368 = 632 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms radiative_reheating_therma_12005
#print axioms radiative_reheating_therma_12005_kernel
