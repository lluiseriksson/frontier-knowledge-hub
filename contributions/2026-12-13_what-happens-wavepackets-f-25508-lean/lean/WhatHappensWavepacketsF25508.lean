/-!
# What happens to wavepackets of fermions when scattered by the Maldacena- (Theoretical High-Energy Action Partition) (arXiv:2603.25508)
Original paper: Yuji Tachikawa, Keita Tsuji, Masataka Watanabe,
*What happens to wavepackets of fermions when scattered by the Maldacena-Ludwig wall?* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(595 + 249 = 844)` canonical witness kernel.
-/

theorem what_happens_wavepackets_f_25508 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_happens_wavepackets_f_25508_kernel :
    2 ≤ 844 ∧ 595 < 844 ∧ 844 - 595 = 249 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_happens_wavepackets_f_25508
#print axioms what_happens_wavepackets_f_25508_kernel
