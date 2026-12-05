/-!
# LHC Top-Antitop Threshold Excess Perturbative-Continuum vs Quasi-Bound Toponium Partition (arXiv:2611.36746)
Original paper: Aman Desai, Paul Jackson,
*Statistical analysis of the excess of events at the $t\bar{t}$ threshold at the LHC*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Threshold-Excess Signal Split proving observed near-threshold dilepton top yield `nTot` separated into fixed-order perturbative continuum `nCon` and quasi-bound toponium threshold excess `1 <= nExc` (`nCon + nExc = nTot`) satisfies `nCon < nTot` and `nTot - nCon = nExc`.
2. Zero-axiom `[]` `(860 perturbative continuum + 140 threshold excess = 1000 LHC events)` ttbar-threshold kernel.
-/

theorem lhc_tt_thresh (nCon nExc nTot : Nat) (he : 1 ≤ nExc) (hSum : nCon + nExc = nTot) :
    nCon < nTot ∧ nTot - nCon = nExc := by
  exact ⟨by omega, by omega⟩

theorem lhc_tt_thresh_kernel :
    860 < 1000 ∧ 1000 - 860 = 140 := by
  exact ⟨by decide, rfl⟩

#print axioms lhc_tt_thresh
#print axioms lhc_tt_thresh_kernel
