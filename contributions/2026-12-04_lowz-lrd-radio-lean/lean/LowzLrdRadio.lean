/-!
# Low-Redshift Little-Red-Dot Radio-Detection vs Upper-Limit Census Split (arXiv:2611.34144)
Original paper: Ailing Wang, Tao An, Ruqiu Lin,
*Radio Emission From Low-redshift Little Red Dots*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Low-z LRD Radio Partition proving partitioning `tot` low-redshift Little Red Dots into radio-detected emitters `1 <= nDet` and non-detected upper limits `nLim` (`nDet + nLim = tot`) satisfies `nLim < tot` and `tot - nDet = nLim`.
2. Zero-axiom `[]` `(12 radio-detected + 68 upper limits = 80 low-z LRDs)` low-z LRD radio kernel.
-/

theorem lowz_lrd_radio (nDet nLim tot : Nat) (hd : 1 ≤ nDet) (hSum : nDet + nLim = tot) :
    nLim < tot ∧ tot - nDet = nLim := by
  exact ⟨by omega, by omega⟩

theorem lowz_lrd_radio_kernel :
    68 < 80 ∧ 80 - 12 = 68 := by
  exact ⟨by decide, rfl⟩

#print axioms lowz_lrd_radio
#print axioms lowz_lrd_radio_kernel
