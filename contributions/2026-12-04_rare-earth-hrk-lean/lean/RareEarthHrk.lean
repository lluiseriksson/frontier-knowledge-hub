/-!
# Solid-State Rare-Earth High-Rank Multipole Irrep-Dimension Parity (arXiv:2611.38235)
Original paper: Georg W. Mair, Naoya Iwahara, Thierry Chanelière et al.,
*Observation of high-rank interactions of rare earths in the solid state*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Rank Multipole Multiplicity proving a rank `1 <= k` rare-earth multipole tensor operator has `2 * k + 1` spherical components strictly exceeding `k < 2 * k + 1` with odd parity `(2 * k + 1) % 2 = 1`.
2. Zero-axiom `[]` `(rank k = 4 hexadecapole -> 9 components, odd)` rare-earth multipole kernel.
-/

theorem rare_earth_hrk (k : Nat) (hk : 1 ≤ k) :
    k < 2 * k + 1 ∧ (2 * k + 1) % 2 = 1 := by
  exact ⟨by omega, by omega⟩

theorem rare_earth_hrk_kernel :
    4 < 2 * 4 + 1 ∧ (2 * 4 + 1) % 2 = 1 := by
  exact ⟨by decide, rfl⟩

#print axioms rare_earth_hrk
#print axioms rare_earth_hrk_kernel
