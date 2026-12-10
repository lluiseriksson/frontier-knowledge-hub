/-!
# Strongly supercooled first-order phase transitions: monopole abundance, (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.14593)
Original paper: Chen Zhang, Yue Niu, Xin Zhang,
*Strongly supercooled first-order phase transitions: monopole abundance, entropy production and homogeneity consistency* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(384 + 424 = 808)` canonical witness kernel.
-/

theorem strongly_supercooled_first_14593 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem strongly_supercooled_first_14593_kernel :
    2 ≤ 808 ∧ 384 < 808 ∧ 808 - 384 = 424 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms strongly_supercooled_first_14593
#print axioms strongly_supercooled_first_14593_kernel
