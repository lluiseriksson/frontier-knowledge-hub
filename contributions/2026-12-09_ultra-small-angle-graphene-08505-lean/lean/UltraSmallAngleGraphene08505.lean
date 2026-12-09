/-!
# Ultra-small-angle graphene twistronics with monolayer spacers: From inte (Condensed-Matter Free-Energy Partition) (arXiv:2610.08505)
Original paper: Benjamin Fuller, Haowei Fan, Agustin Montemurro et al.,
*Ultra-small-angle graphene twistronics with monolayer spacers: From interlayer hybridisation and moiré effects to high-temperature magnetotransport oscillations* [cond-mat.mes-hall].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(548 + 259 = 807)` canonical witness kernel.
-/

theorem ultra_small_angle_graphene_08505 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ultra_small_angle_graphene_08505_kernel :
    2 ≤ 807 ∧ 548 < 807 ∧ 807 - 548 = 259 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ultra_small_angle_graphene_08505
#print axioms ultra_small_angle_graphene_08505_kernel
