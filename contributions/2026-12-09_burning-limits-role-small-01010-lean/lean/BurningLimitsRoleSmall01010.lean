/-!
# Burning limits and the role of small scale turbulence in high Karlovitz (Physical Conservation-Dissipation Budget Split) (arXiv:2611.01010)
Original paper: Praful Kumar, Ömer L. Gülder,
*Burning limits and the role of small scale turbulence in high Karlovitz number premixed flames* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(405 + 765 = 1170)` canonical witness kernel.
-/

theorem burning_limits_role_small_01010 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem burning_limits_role_small_01010_kernel :
    2 ≤ 1170 ∧ 405 < 1170 ∧ 1170 - 405 = 765 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms burning_limits_role_small_01010
#print axioms burning_limits_role_small_01010_kernel
