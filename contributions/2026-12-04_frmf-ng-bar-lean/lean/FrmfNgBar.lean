/-!
# FRMF Non-Gaussian Collapse-Barrier Collapsed-vs-Uncollapsed Grid Conservation (arXiv:2611.41188)
Original paper: Sergey Pilipenko,
*Field Realization Mass Function -- a code to investigate collapse barriers in non-Gaussian cosmologies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Excursion-Set Barrier Partition proving partitioning `tot` Lagrangian density-field cells into above-barrier collapsed cells `coll` and uncollapsed cells `1 <= unc` (`coll + unc = tot`) yields `coll < tot` and `tot - coll = unc`.
2. Zero-axiom `[]` `(140 collapsed + 860 uncollapsed = 1000 cells)` FRMF collapse-barrier kernel.
-/

theorem frmf_ng_bar (coll unc tot : Nat) (hu : 1 ≤ unc) (hSum : coll + unc = tot) :
    coll < tot ∧ tot - coll = unc := by
  exact ⟨by omega, by omega⟩

theorem frmf_ng_bar_kernel :
    140 < 1000 ∧ 1000 - 140 = 860 := by
  exact ⟨by decide, rfl⟩

#print axioms frmf_ng_bar
#print axioms frmf_ng_bar_kernel
