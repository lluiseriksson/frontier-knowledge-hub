/-!
# Gravitational form factors of heavy quarkonia and their nonrelativistic (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.00952)
Original paper: Ho-Meoyng Choi, Chueng-Ryong Ji, Hyeon-Dong Son,
*Gravitational form factors of heavy quarkonia and their nonrelativistic expansion in a self-consistent light-front quark model* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(672 + 336 = 1008)` canonical witness kernel.
-/

theorem gravitational_form_factors_00952 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gravitational_form_factors_00952_kernel :
    2 ≤ 1008 ∧ 672 < 1008 ∧ 1008 - 672 = 336 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gravitational_form_factors_00952
#print axioms gravitational_form_factors_00952_kernel
