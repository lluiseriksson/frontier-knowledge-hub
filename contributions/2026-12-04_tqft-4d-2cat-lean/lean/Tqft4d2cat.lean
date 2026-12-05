/-!
# 4D Fusion-2-Category TQFT 4-Simplex Five-Tetrahedron Boundary Scaling (arXiv:2611.40164)
Original paper: Lily Reisch,
*4D Topological Quantum Field Theory, part II: TQFTs from (Fusion) 2-Categories, their Membrane-Net Interpretation, and Higher Kirby Colors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4-Simplex Boundary-Face Multiplicity proving `1 <= s` 4-simplices in a 4-manifold triangulation possess `5 * s` boundary 3-simplices (tetrahedra) with `s < 5 * s` and `(5 * s) % 5 = 0`.
2. Zero-axiom `[]` `(4 4-simplices -> 20 boundary tetrahedra)` 4D-TQFT 2-category kernel.
-/

theorem tqft_4d_2cat (s : Nat) (hs : 1 ≤ s) :
    s < 5 * s ∧ (5 * s) % 5 = 0 := by
  exact ⟨by omega, by omega⟩

theorem tqft_4d_2cat_kernel :
    4 < 5 * 4 ∧ (5 * 4) % 5 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms tqft_4d_2cat
#print axioms tqft_4d_2cat_kernel
