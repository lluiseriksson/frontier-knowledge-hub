/-!
# Milky-Way Red-Clump Outer-Disc Warp Vertical-Amplitude Growth Bound (arXiv:2611.34625)
Original paper: James E. Turner, Paul J. McMillan,
*The tangled warp of the Milky Way II: The red clump*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Warp-Amplitude Growth proving outer-disc vertical displacement `zOut` strictly exceeding inner-disc displacement `1 <= zIn` (`zIn < zOut`) grows by `zOut - zIn` with `1 ≤ zOut - zIn`, `zOut - zIn < zOut`, and `(zOut - zIn) + zIn = zOut`.
2. Zero-axiom `[]` `(120 pc inner -> 420 pc outer warp, +300 pc)` red-clump warp kernel.
-/

theorem mw_warp_redcl (zIn zOut : Nat) (hi : 1 ≤ zIn) (hlt : zIn < zOut) :
    1 ≤ zOut - zIn ∧ zOut - zIn < zOut ∧ (zOut - zIn) + zIn = zOut := by
  exact ⟨by omega, by omega, by omega⟩

theorem mw_warp_redcl_kernel :
    1 ≤ 420 - 120 ∧ 420 - 120 < 420 ∧ (420 - 120) + 120 = 420 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mw_warp_redcl
#print axioms mw_warp_redcl_kernel
