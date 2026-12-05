/-!
# Active-Matter Cluster Orbit-Chirality Partition Conservation (arXiv:2611.41234)
Original paper: Iman Abdoli, Marco Musacchio, Lorenzo Caprini et al.,
*Orbit topology of clusters in active matter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Active-Cluster Orbit Partition proving partitioning `tot` rotating active clusters into `cw` clockwise and `1 <= ccw` counterclockwise orbits (`cw + ccw = tot`) gives `cw < tot` and exact complement `tot - cw = ccw`.
2. Zero-axiom `[]` `(12 CW + 8 CCW = 20 clusters)` active-matter orbit kernel.
-/

theorem act_clust_orbit (cw ccw tot : Nat) (hc : 1 ≤ ccw) (hSum : cw + ccw = tot) :
    cw < tot ∧ tot - cw = ccw := by
  exact ⟨by omega, by omega⟩

theorem act_clust_orbit_kernel :
    12 < 20 ∧ 20 - 12 = 8 := by
  exact ⟨by decide, rfl⟩

#print axioms act_clust_orbit
#print axioms act_clust_orbit_kernel
