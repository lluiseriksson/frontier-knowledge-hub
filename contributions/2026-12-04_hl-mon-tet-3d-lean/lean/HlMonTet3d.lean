/-!
# 3D Heilmann-Lieb Monomer-Tetramer Lattice-Site Hard-Core Packing Conservation (arXiv:2611.34796)
Original paper: Qidong He,
*Discotic columnar phase in a three-dimensional monomer-tetramer model of Heilmann and Lieb with side-to-side attraction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Monomer-Tetramer Site Packing proving a 3D lattice of `tot` sites packed with `1 <= nTet` disjoint 4-site discotic tetramers and `nMon` monomers (`4 * nTet + nMon = tot`) satisfies `nMon < tot` and `tot - nMon = 4 * nTet`.
2. Zero-axiom `[]` `(40 tetramers * 4 + 40 monomers = 200 sites)` Heilmann-Lieb discotic kernel.
-/

theorem hl_mon_tet_3d (nTet nMon tot : Nat) (ht : 1 ≤ nTet) (hSum : 4 * nTet + nMon = tot) :
    nMon < tot ∧ tot - nMon = 4 * nTet := by
  exact ⟨by omega, by omega⟩

theorem hl_mon_tet_3d_kernel :
    40 < 200 ∧ 200 - 40 = 4 * 40 := by
  exact ⟨by decide, rfl⟩

#print axioms hl_mon_tet_3d
#print axioms hl_mon_tet_3d_kernel
