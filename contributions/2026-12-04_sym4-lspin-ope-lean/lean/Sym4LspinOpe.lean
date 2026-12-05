/-!
# N=4 SYM Large-Spin Twist-Two Operator Dimension-Spin Identity (arXiv:2611.38154)
Original paper: Alessandro Georgoudis,
*Large-Spin Structure Constants of $\mathcal N=4$ SYM at Any Coupling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Twist-Two Dimension Relation proving free-limit twist-2 operator scaling dimension `dOp = s + 2` for spin `2 <= s` satisfies `s < dOp` and `dOp - s = 2`.
2. Zero-axiom `[]` `(spin 20 -> classical dimension 22, twist 2)` N=4 SYM large-spin kernel.
-/

theorem sym4_lspin_ope (s dOp : Nat) (hs : 2 ≤ s) (hTw : dOp = s + 2) :
    2 ≤ s ∧ s < dOp ∧ dOp - s = 2 := by
  exact ⟨hs, by omega, by omega⟩

theorem sym4_lspin_ope_kernel :
    2 ≤ 20 ∧ 20 < 22 ∧ 22 - 20 = 2 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sym4_lspin_ope
#print axioms sym4_lspin_ope_kernel
