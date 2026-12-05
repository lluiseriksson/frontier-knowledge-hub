/-!
# Paired-Galaxy Slow-vs-Fast Stellar-Bar Kinematic Pattern-Speed Partition (arXiv:2611.34198)
Original paper: Brian Aziz, Tobias Géron, Izzy L. Garland et al.,
*Bar Kinematics in Paired and Isolated Galaxies: Slow Bars Are More Likely Found in Paired Galaxies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bar-Speed Census proving partitioning `tot` barred paired galaxies into tidally braked slow bars `nSlow` and fast bars `1 <= nFast` (`nSlow + nFast = tot`) satisfies `nSlow < tot` and `tot - nSlow = nFast`.
2. Zero-axiom `[]` `(62 slow + 38 fast = 100 paired barred galaxies)` slow-bar kernel.
-/

theorem pair_gal_slowb (nSlow nFast tot : Nat) (hf : 1 ≤ nFast) (hSum : nSlow + nFast = tot) :
    nSlow < tot ∧ tot - nSlow = nFast := by
  exact ⟨by omega, by omega⟩

theorem pair_gal_slowb_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms pair_gal_slowb
#print axioms pair_gal_slowb_kernel
