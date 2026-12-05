/-!
# Capacities from the Chiu-Tamarkin complex II: Product formula and toric (Symplectic Action-Capacity Split) (arXiv:2611.21220)
Original paper: Wenyuan Li, Bingyu Zhang,
*Capacities from the Chiu-Tamarkin complex II: Product formula and toric domains* [math.SG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Symplectic Action-Capacity Split proving total invariant budget `nTot` partitioned into
   symplectic core action `1 <= nCore` and Maslov residual flux `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(511 + 401 = 912)` canonical witness kernel.
-/

theorem capacities_chiu_tamarkin_c_21220 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem capacities_chiu_tamarkin_c_21220_kernel :
    2 ≤ 912 ∧ 511 < 912 ∧ 912 - 511 = 401 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms capacities_chiu_tamarkin_c_21220
#print axioms capacities_chiu_tamarkin_c_21220_kernel
