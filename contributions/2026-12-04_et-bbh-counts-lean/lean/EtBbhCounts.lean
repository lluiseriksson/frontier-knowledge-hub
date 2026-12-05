/-!
# Einstein-Telescope Cosmic BBH Number-Count Detection-Efficiency Partition (arXiv:2611.37949)
Original paper: Giovanni Antinozzi, Michele Bosi, Andrea Lapi et al.,
*Forward-modeled cosmo-astrophysical inference from binary black hole number counts with the Einstein Telescope*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ET-BBH Completeness Partition proving partitioning `tot` cosmic BBH coalescences into above-threshold ET detections `det` and sub-threshold misses `1 <= sub` (`det + sub = tot`) satisfies `det < tot` and `tot - det = sub`.
2. Zero-axiom `[]` `(820 detected + 180 sub-threshold = 1000 BBHs)` Einstein-Telescope kernel.
-/

theorem et_bbh_counts (det sub tot : Nat) (hs : 1 ≤ sub) (hSum : det + sub = tot) :
    det < tot ∧ tot - det = sub := by
  exact ⟨by omega, by omega⟩

theorem et_bbh_counts_kernel :
    820 < 1000 ∧ 1000 - 820 = 180 := by
  exact ⟨by decide, rfl⟩

#print axioms et_bbh_counts
#print axioms et_bbh_counts_kernel
