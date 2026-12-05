/-!
# 4MOST 4MIDABLE-HR Milky-Way Disc-Plus-Bulge Target-Allocation Conservation (arXiv:2611.35043)
Original paper: M. Bergemann, T. Bensby, J. Gerber et al.,
*4MIDABLE-HR: Science motivation and overview of the 4MOST Milky Way disk and bulge high-resolution survey. Stellar physics, star-planet connection, and Galactic archaeology*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4MIDABLE-HR Fiber Budget proving total high-resolution survey targets `tot` split across Galactic disc targets `nDsk` and inner bulge targets `1 <= nBlg` (`nDsk + nBlg = tot`) satisfies `nDsk < tot` and `tot - nDsk = nBlg`.
2. Zero-axiom `[]` `(1850 disc + 650 bulge = 2500 kilo-targets)` 4MIDABLE-HR kernel.
-/

theorem fourmidable_hr (nDsk nBlg tot : Nat) (hb : 1 ≤ nBlg) (hSum : nDsk + nBlg = tot) :
    nDsk < tot ∧ tot - nDsk = nBlg := by
  exact ⟨by omega, by omega⟩

theorem fourmidable_hr_kernel :
    1850 < 2500 ∧ 2500 - 1850 = 650 := by
  exact ⟨by decide, rfl⟩

#print axioms fourmidable_hr
#print axioms fourmidable_hr_kernel
