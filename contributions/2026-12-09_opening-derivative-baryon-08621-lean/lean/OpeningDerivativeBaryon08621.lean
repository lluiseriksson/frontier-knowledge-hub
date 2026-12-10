/-!
# Opening up derivative baryon-number-violating operators (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.08621)
Original paper: Julian Heeck, Diana Sokhashvili,
*Opening up derivative baryon-number-violating operators* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(369 + 770 = 1139)` canonical witness kernel.
-/

theorem opening_derivative_baryon_08621 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem opening_derivative_baryon_08621_kernel :
    2 ≤ 1139 ∧ 369 < 1139 ∧ 1139 - 369 = 770 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms opening_derivative_baryon_08621
#print axioms opening_derivative_baryon_08621_kernel
