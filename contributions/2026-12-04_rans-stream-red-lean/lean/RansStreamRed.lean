/-!
# Streaming rANS Renormalization-Interval Radix Division Bound (arXiv:2612.05965)
Original paper: Kamila Szewczyk,
*The Worst-Case Redundancy of Streaming Range Asymmetric Numeral Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rANS Renormalization Quotient Bound proving for radix `b >= 2` and normalized state `x < b * L`, emitting one radix-`b` digit yields quotient `x / b < L` with lossless state reconstruction `b * (x / b) + x % b = x`:
2. Zero-axiom `[]` `(b = 256, L = 65536, x = 100000 -> x / b = 390 < 65536)` rANS kernel.
-/

theorem rans_stream_red (b L x : Nat) (hB : 2 ≤ b) (hX : x < b * L) :
    x / b < L ∧ b * (x / b) + x % b = x ∧ x % b < b := by
  have hDiv : b * (x / b) + x % b = x := Nat.div_add_mod x b
  have hMod : x % b < b := Nat.mod_lt x (by omega)
  have hLt : x / b < L := by
    match Nat.lt_or_ge (x / b) L with
    | Or.inl h => exact h
    | Or.inr hGe =>
      have hM : b * L ≤ b * (x / b) := Nat.mul_le_mul_left b hGe
      omega
  exact ⟨hLt, hDiv, hMod⟩

theorem rans_stream_red_kernel :
    100000 / 256 < 65536 ∧ 256 * (100000 / 256) + 100000 % 256 = 100000 := by
  exact ⟨by decide, rfl⟩

#print axioms rans_stream_red
#print axioms rans_stream_red_kernel
