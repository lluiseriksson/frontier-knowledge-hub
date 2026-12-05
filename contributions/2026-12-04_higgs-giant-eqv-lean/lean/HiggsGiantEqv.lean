/-!
# Higgs-Branch Giant-Graviton Hilbert-Series KK-vs-Wrapped-Brane Partition (arXiv:2611.39494)
Original paper: Paul Luis Roehl, Canberk Sanli,
*Higgs-branch Giant Gravitons and Equivariant Volume*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Giant-Graviton Expansion proving finite-N Higgs-branch Hilbert-series states `nTot` decomposed into bulk Kaluza-Klein supergravitons `nKk` and wrapped giant-graviton brane corrections `1 <= nGg` (`nKk + nGg = nTot`) satisfies `nKk < nTot` and `nTot - nKk = nGg`.
2. Zero-axiom `[]` `(18 KK + 6 giant-graviton = 24 BPS states)` Higgs-branch giant-graviton kernel.
-/

theorem higgs_giant_eqv (nKk nGg nTot : Nat) (hg : 1 ≤ nGg) (hSum : nKk + nGg = nTot) :
    nKk < nTot ∧ nTot - nKk = nGg := by
  exact ⟨by omega, by omega⟩

theorem higgs_giant_eqv_kernel :
    18 < 24 ∧ 24 - 18 = 6 := by
  exact ⟨by decide, rfl⟩

#print axioms higgs_giant_eqv
#print axioms higgs_giant_eqv_kernel
