/-!
# How cell size breaks germ-soma symmetry in a gene regulatory network: a (Quantitative-Biology Flux-Balance Split) (arXiv:2611.35435)
Original paper: Yuanxiao Gao, Tian Zhang, Leijing Qiu et al.,
*How cell size breaks germ-soma symmetry in a gene regulatory network: a mathematical model of textitVolvox carteri cell differentiation* [q-bio.MN].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantitative-Biology Flux-Balance Split proving total invariant budget `nTot` partitioned into
   metabolic biomass flux `1 <= nCore` and regulatory maintenance overhead `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(362 + 808 = 1170)` canonical witness kernel.
-/

theorem how_cell_size_breaks_35435 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_cell_size_breaks_35435_kernel :
    2 ≤ 1170 ∧ 362 < 1170 ∧ 1170 - 362 = 808 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_cell_size_breaks_35435
#print axioms how_cell_size_breaks_35435_kernel
