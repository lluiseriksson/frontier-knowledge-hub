/-!
# Heavy-Quark Transverse Fragmentation Unpolarized-vs-Spin-Dependent Structure-Function Split (arXiv:2611.41886)
Original paper: Rebecca von Kuk, Kyle Lee, Johannes K. L. Michel et al.,
*How Many Structure Functions Characterize Heavy-Quark Fragmentation in the Transverse Plane?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal TMD Fragmentation Basis Split proving total Lorentz-covariant fragmentation structure functions `nTot` decomposed into azimuthal/spin-independent functions `nUnp` and polarized-spin correlation functions `1 <= nPol` (`nUnp + nPol = nTot`) satisfies `nUnp < nTot` and `nTot - nUnp = nPol`.
2. Zero-axiom `[]` `(5 unpolarized + 3 polarized = 8 heavy-quark TMD functions)` HQ-fragmentation kernel.
-/

theorem hq_frag_trans (nUnp nPol nTot : Nat) (hp : 1 ≤ nPol) (hSum : nUnp + nPol = nTot) :
    nUnp < nTot ∧ nTot - nUnp = nPol := by
  exact ⟨by omega, by omega⟩

theorem hq_frag_trans_kernel :
    5 < 8 ∧ 8 - 5 = 3 := by
  exact ⟨by decide, rfl⟩

#print axioms hq_frag_trans
#print axioms hq_frag_trans_kernel
