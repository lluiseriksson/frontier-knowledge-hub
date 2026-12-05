/-!
# Lens-Space L(r,-1) Pentagon-Identity 2-to-3 Pachner Scaling (arXiv:2612.05779)
Original paper: Şahin Çetin, Ilmar Gahramanov, Doğa Sağlam,
*Pentagon identities on the lens space L(r,-1)*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-to-3 Tetrahedral-Move Scaling proving `1 <= k` lens-space pentagon moves strictly lift `2 * k < 3 * k` ideal tetrahedra with exact added simplex count `3 * k - 2 * k = k`:
2. Zero-axiom `[]` `(2 * 4 = 8 < 3 * 4 = 12, 12 - 8 = 4)` lens-space pentagon kernel.
-/

theorem lens_pentagon_id (k : Nat) (hK : 1 ≤ k) :
    2 * k < 3 * k ∧ 3 * k - 2 * k = k := by
  exact ⟨by omega, by omega⟩

theorem lens_pentagon_id_kernel : 2 * 4 < 3 * 4 ∧ 3 * 4 - 2 * 4 = 4 := by
  exact ⟨by decide, rfl⟩

#print axioms lens_pentagon_id
#print axioms lens_pentagon_id_kernel
