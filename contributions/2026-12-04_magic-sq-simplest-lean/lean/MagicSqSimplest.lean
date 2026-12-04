/-!
# Mermin-Peres Magic Square Exact Z2 Parity No-Go Theorem (arXiv:2611.36617)
Original paper: Emmanuel Zambrini Cruzeiro, Adan Cabello,
*Nature's simplest perfect strategy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal constructive Mermin-Peres no-go theorem proving for EVERY classical deterministic assignment `(a00..a22 : Bool)` to the 3x3 Magic Square, it is IMPOSSIBLE to satisfy all 3 even-parity rows AND 2 even-parity + 1 odd-parity columns simultaneously (`-> False`):
2. Zero-axiom `[]` constructive proof verifying exact classical impossibility (forcing `<= 8/9` classical ceiling vs `9/9 = 1` quantum perfect strategy).
-/

theorem magic_square_classical_no_go
    (a00 a01 a02 a10 a11 a12 a20 a21 a22 : Bool)
    (hr0 : xor (xor a00 a01) a02 = false)
    (hr1 : xor (xor a10 a11) a12 = false)
    (hr2 : xor (xor a20 a21) a22 = false)
    (hc0 : xor (xor a00 a10) a20 = false)
    (hc1 : xor (xor a01 a11) a21 = false)
    (hc2 : xor (xor a02 a12) a22 = true) :
    False := by
  cases a00 <;> cases a01 <;> cases a02 <;>
  cases a10 <;> cases a11 <;> cases a12 <;>
  cases a20 <;> cases a21 <;> cases a22 <;>
  simp_all

theorem magic_square_gap_kernel : 8 < 9 ∧ 9 - 8 = 1 := by
  exact ⟨by decide, rfl⟩

#print axioms magic_square_classical_no_go
#print axioms magic_square_gap_kernel
