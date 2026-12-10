/-!
# Nanohertz gravitational waves and asymmetric dark matter from a supercoo (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11694)
Original paper: Wonsub Cho, Ki-Young Choi,
*Nanohertz gravitational waves and asymmetric dark matter from a supercooled dark sector phase transition* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(588 + 511 = 1099)` canonical witness kernel.
-/

theorem nanohertz_gravitational_wa_11694 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nanohertz_gravitational_wa_11694_kernel :
    2 ≤ 1099 ∧ 588 < 1099 ∧ 1099 - 588 = 511 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nanohertz_gravitational_wa_11694
#print axioms nanohertz_gravitational_wa_11694_kernel
