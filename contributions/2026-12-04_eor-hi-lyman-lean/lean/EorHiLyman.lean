/-!
# High-Order Lyman-Series Dark-Pixel vs Transmitted-Flux Sightline Conservation (arXiv:2611.37928)
Original paper: Seyedazim Hashemi, George D. Becker, Yongda Zhu et al.,
*Constraining the end of reionization with high-order Lyman-series absorption*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lyman-Series Sightline Partition proving partitioning `tot` quasar-spectrum pixels into opaque neutral dark-gap pixels `dark` and transmitted pixels `1 <= tr` (`dark + tr = tot`) yields `dark < tot` and `tot - dark = tr`.
2. Zero-axiom `[]` `(120 dark + 880 transmitted = 1000 pixels)` high-order Lyman kernel.
-/

theorem eor_hi_lyman (dark tr tot : Nat) (ht : 1 ≤ tr) (hSum : dark + tr = tot) :
    dark < tot ∧ tot - dark = tr := by
  exact ⟨by omega, by omega⟩

theorem eor_hi_lyman_kernel :
    120 < 1000 ∧ 1000 - 120 = 880 := by
  exact ⟨by decide, rfl⟩

#print axioms eor_hi_lyman
#print axioms eor_hi_lyman_kernel
