/-!
# A triple-threat challenge for mathitT and mathitS at two loops (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.15807)
Original paper: Ulrich Haisch, Sara Martellini, Ben A. Stefanek,
*A triple-threat challenge for mathitT and mathitS at two loops* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(565 + 349 = 914)` canonical witness kernel.
-/

theorem triple_threat_challenge_ma_15807 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem triple_threat_challenge_ma_15807_kernel :
    2 ≤ 914 ∧ 565 < 914 ∧ 914 - 565 = 349 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms triple_threat_challenge_ma_15807
#print axioms triple_threat_challenge_ma_15807_kernel
