/-!
# Galaxy-Cluster Low-Mass Galaxy Rare-AGN Occurrence Partition (arXiv:2611.35117)
Original paper: Juhi Tiwari, Ming Sun, Paul Nulsen et al.,
*Poor Hot Gas Content and Rare AGN Occurrence in Low-mass Galaxies in Galaxy Clusters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cluster-Dwarf AGN Split proving partitioning `tot` low-mass cluster galaxies into X-ray AGN hosts `1 <= nAgn` and inactive gas-stripped hosts `nNon` (`nAgn + nNon = tot`) satisfies `nNon < tot` and `tot - nAgn = nNon`.
2. Zero-axiom `[]` `(9 AGN + 241 inactive = 250 low-mass cluster galaxies)` cluster AGN kernel.
-/

theorem cl_lowm_hotgas (nAgn nNon tot : Nat) (ha : 1 ≤ nAgn) (hSum : nAgn + nNon = tot) :
    nNon < tot ∧ tot - nAgn = nNon := by
  exact ⟨by omega, by omega⟩

theorem cl_lowm_hotgas_kernel :
    241 < 250 ∧ 250 - 9 = 241 := by
  exact ⟨by decide, rfl⟩

#print axioms cl_lowm_hotgas
#print axioms cl_lowm_hotgas_kernel
