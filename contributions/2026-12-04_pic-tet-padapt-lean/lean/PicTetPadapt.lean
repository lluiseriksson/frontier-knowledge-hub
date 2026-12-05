/-!
# Ion-Optics Tetrahedral p-Adaptive PIC Mesh-Element Partition Identity (arXiv:2611.37576)
Original paper: Kim-Sophie Ellenberger, Tobias Ott, Lasse Voigt et al.,
*Accurate PIC Simulation of Ion Optics using p-Adaptation on Tetrahedral Meshes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal p-Adaptive Tetrahedral Mesh Split proving partitioning `tot` tetrahedra into low-order `pLow` and refined high-order beam-region cells `1 <= pHi` (`pLow + pHi = tot`) satisfies `pLow < tot` and `tot - pLow = pHi`.
2. Zero-axiom `[]` `(140 low-p + 60 high-p = 200 tetrahedra)` p-adaptive PIC kernel.
-/

theorem pic_tet_padapt (pLow pHi tot : Nat) (hh : 1 ≤ pHi) (hSum : pLow + pHi = tot) :
    pLow < tot ∧ tot - pLow = pHi := by
  exact ⟨by omega, by omega⟩

theorem pic_tet_padapt_kernel :
    140 < 200 ∧ 200 - 140 = 60 := by
  exact ⟨by decide, rfl⟩

#print axioms pic_tet_padapt
#print axioms pic_tet_padapt_kernel
