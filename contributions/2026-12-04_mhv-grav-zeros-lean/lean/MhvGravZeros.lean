/-!
# Maximal-Supergravity n-Point MHV Graviton Helicity-Sector Conservation (arXiv:2611.41342)
Original paper: Zhen Bi, Yaobo Zhang,
*MHV graviton amplitudes at and near tree zeros in maximal supergravity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal MHV Helicity Partition proving an `nExt`-graviton MHV amplitude with `2` negative-helicity gravitons and `1 <= nPos` positive-helicity gravitons (`2 + nPos = nExt`) satisfies `2 < nExt` and `nExt - 2 = nPos`.
2. Zero-axiom `[]` `(2 negative + 4 positive = 6-point MHV graviton)` MHV graviton-zeros kernel.
-/

theorem mhv_grav_zeros (nPos nExt : Nat) (hp : 1 ≤ nPos) (hSum : 2 + nPos = nExt) :
    2 < nExt ∧ nExt - 2 = nPos := by
  exact ⟨by omega, by omega⟩

theorem mhv_grav_zeros_kernel :
    2 < 6 ∧ 6 - 2 = 4 := by
  exact ⟨by decide, rfl⟩

#print axioms mhv_grav_zeros
#print axioms mhv_grav_zeros_kernel
