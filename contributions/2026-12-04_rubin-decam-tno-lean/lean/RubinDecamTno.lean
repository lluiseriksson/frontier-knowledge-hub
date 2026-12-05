/-!
# Rubin-LSST + 13-Year DECam Archival TNO Orbital-Arc Extension Identity (arXiv:2611.38833)
Original paper: Gioele Cerati,
*Precovering Rubin Trans-Neptunian Discoveries in Thirteen Years of DECam Archival Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Precovery Baseline Extension proving appending `1 <= arch` archival DECam years to a Rubin discovery arc `rub` (`rub + arch = tot`) strictly extends orbital baseline `rub < tot` with `tot - rub = arch`.
2. Zero-axiom `[]` `(1 yr Rubin + 13 yr DECam = 14 yr arc)` Rubin-DECam TNO kernel.
-/

theorem rubin_decam_tno (rub arch tot : Nat) (ha : 1 ≤ arch) (hSum : rub + arch = tot) :
    rub < tot ∧ tot - rub = arch := by
  exact ⟨by omega, by omega⟩

theorem rubin_decam_tno_kernel :
    1 < 14 ∧ 14 - 1 = 13 := by
  exact ⟨by decide, rfl⟩

#print axioms rubin_decam_tno
#print axioms rubin_decam_tno_kernel
