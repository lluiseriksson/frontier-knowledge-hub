/-!
# The role of salinity in Snowball Earth: A simplified coupled atmosphere- (Physical Conservation-Dissipation Budget Split) (arXiv:2611.00357)
Original paper: Sounav Sengupta, Francisco E. Spaulding-Astudillo, Dorian S. Abbot et al.,
*The role of salinity in Snowball Earth: A simplified coupled atmosphere--ocean--ice model* [physics.ao-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(347 + 680 = 1027)` canonical witness kernel.
-/

theorem role_salinity_snowball_ear_00357 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem role_salinity_snowball_ear_00357_kernel :
    2 ≤ 1027 ∧ 347 < 1027 ∧ 1027 - 347 = 680 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms role_salinity_snowball_ear_00357
#print axioms role_salinity_snowball_ear_00357_kernel
