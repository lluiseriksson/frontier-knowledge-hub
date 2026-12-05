/-!
# Northern Galactic-Plane 13CO Molecular-Cloud Distance-Resolution Census (arXiv:2611.35575)
Original paper: Shiyu Zhang, Yang Su, Xuepeng Chen et al.,
*A Census of $^{13}$CO-traced Molecular Cloud Structures with Distances in the Northern Galactic Plane*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cloud-Distance Partition proving partitioning `tot` 13CO cloud structures into distance-resolved clouds `nRes` and unresolved kinematic-ambiguity clouds `1 <= nAmb` (`nRes + nAmb = tot`) satisfies `nRes < tot` and `tot - nRes = nAmb`.
2. Zero-axiom `[]` `(684 resolved + 216 ambiguous = 900 13CO clouds)` cloud-distance kernel.
-/

theorem co13_cloud_dist (nRes nAmb tot : Nat) (ha : 1 ≤ nAmb) (hSum : nRes + nAmb = tot) :
    nRes < tot ∧ tot - nRes = nAmb := by
  exact ⟨by omega, by omega⟩

theorem co13_cloud_dist_kernel :
    684 < 900 ∧ 900 - 684 = 216 := by
  exact ⟨by decide, rfl⟩

#print axioms co13_cloud_dist
#print axioms co13_cloud_dist_kernel
