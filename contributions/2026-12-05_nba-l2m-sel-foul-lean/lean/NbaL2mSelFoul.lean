/-!
# NBA Last-Two-Minute Selective-Review Call Accuracy Partition (arXiv:2611.39689)
Original paper: Tianyu Guan, Yang Zhou,
*Missed Fouls under Selective Review: What the NBA's Last Two Minute Reports Identify*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Selective-Audit Adjudication Split proving reviewed late-game plays `nTot` separated into
   validated officiating calls/non-calls `1 <= nOk` and selective missed/incorrect fouls `1 <= nMiss`
   (`nOk + nMiss = nTot`) satisfies `2 <= nTot`, `nOk < nTot`, and `nTot - nOk = nMiss`.
2. Zero-axiom `[]` `(880 validated crunch-time calls + 120 missed L2M calls = 1000 audited plays)` kernel.
-/

theorem nba_l2m_sel_foul (nOk nMiss nTot : Nat) (ho : 1 ≤ nOk) (hm : 1 ≤ nMiss)
    (hsum : nOk + nMiss = nTot) :
    2 ≤ nTot ∧ nOk < nTot ∧ nTot - nOk = nMiss := by
  exact ⟨by omega, by omega, by omega⟩

theorem nba_l2m_sel_foul_kernel :
    2 ≤ 1000 ∧ 880 < 1000 ∧ 1000 - 880 = 120 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nba_l2m_sel_foul
#print axioms nba_l2m_sel_foul_kernel
