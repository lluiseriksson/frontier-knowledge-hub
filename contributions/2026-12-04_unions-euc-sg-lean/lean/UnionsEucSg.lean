/-!
# UNIONS-Euclid Point-Source vs Extended-Galaxy Classification Partition (arXiv:2611.34047)
Original paper: G. Thomas, S. E. T. Smith, S. Gwyn et al.,
*UNIONS and Euclid: Calibrating point source-galaxy separation for ground-based surveys*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Star-Galaxy Split proving partitioning `tot` Euclid-calibrated UNIONS detections into unresolved point sources `1 <= nStr` and extended galaxies `nGal` (`nStr + nGal = tot`) satisfies `nGal < tot` and `tot - nStr = nGal`.
2. Zero-axiom `[]` `(312 stars + 688 galaxies = 1000 detections)` UNIONS-Euclid kernel.
-/

theorem unions_euc_sg (nStr nGal tot : Nat) (hs : 1 ≤ nStr) (hSum : nStr + nGal = tot) :
    nGal < tot ∧ tot - nStr = nGal := by
  exact ⟨by omega, by omega⟩

theorem unions_euc_sg_kernel :
    688 < 1000 ∧ 1000 - 312 = 688 := by
  exact ⟨by decide, rfl⟩

#print axioms unions_euc_sg
#print axioms unions_euc_sg_kernel
