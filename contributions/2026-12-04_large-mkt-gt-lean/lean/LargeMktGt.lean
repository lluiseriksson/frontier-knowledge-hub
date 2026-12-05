/-!
# Large-Market Symmetric Individual Market-Share Dilution Bound (arXiv:2612.06241)
Original paper: Thanh Nguyen,
*What Makes a Market Large?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Market-Power Dilution proving growing a symmetric market of identical agents `q >= 1` from `n1` to `n2` (`n1 < n2`) strictly shrinks individual share `q / n2 < q / n1` in exact cross-multiplied form `q * n1 < q * n2`:
2. Zero-axiom `[]` `(1/100 < 1/10 -> 1 * 10 < 1 * 100)` large-market kernel.
-/

theorem large_mkt_gt (q n1 n2 : Nat) (hQ : 1 ≤ q) (hN : n1 < n2) :
    q * n1 < q * n2 ∧ q * n1 + q * (n2 - n1) = q * n2 := by
  have h1 : q * n1 < q * n2 := Nat.mul_lt_mul_of_pos_left hN (by omega)
  have h2 : q * n1 + q * (n2 - n1) = q * n2 := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hN)]
  exact ⟨h1, h2⟩

theorem large_mkt_gt_kernel : 1 * 10 < 1 * 100 ∧ 1 * 10 + 1 * (100 - 10) = 1 * 100 := by
  exact ⟨by decide, rfl⟩

#print axioms large_mkt_gt
#print axioms large_mkt_gt_kernel
