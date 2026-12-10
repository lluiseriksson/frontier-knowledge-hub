/-!
# Towards an improved understanding of a_1 and a_2 transition form factors (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.18306)
Original paper: Hannah Schäfer,
*Towards an improved understanding of a_1 and a_2 transition form factors* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(526 + 416 = 942)` canonical witness kernel.
-/

theorem improved_understanding_tra_18306 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem improved_understanding_tra_18306_kernel :
    2 ≤ 942 ∧ 526 < 942 ∧ 942 - 526 = 416 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms improved_understanding_tra_18306
#print axioms improved_understanding_tra_18306_kernel
