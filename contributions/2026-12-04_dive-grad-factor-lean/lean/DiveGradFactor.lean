/-!
# Dive-Planner Buhlmann Gradient-Factor Linear Endpoint Interpolation Theorem (arXiv:2612.05016)
Original paper: Hiroki Fukui,
*Do dive planners keep their own gradient factors? An audit of four open-source decompression codes with Lean-proved endpoint theorems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gradient-Factor Ramp Sandwich proving that along ascent depth `0 <= d <= dFirst` with `gfLo <= gfHi`, the integer-scaled gradient factor `gfScaled d = gfHi * dFirst - (gfHi - gfLo) * d` hits exact endpoints `gfScaled 0 = gfHi * dFirst` and `gfScaled dFirst = gfLo * dFirst`, and stays within `[gfLo * dFirst, gfHi * dFirst]`:
2. Zero-axiom `[]` `(gfLo = 30, gfHi = 85, dFirst = 100)` dive-planner endpoint kernel.
-/

def gfScaled (gfLo gfHi dFirst d : Nat) : Nat :=
  gfHi * dFirst - (gfHi - gfLo) * d

theorem dive_grad_factor (gfLo gfHi dFirst d : Nat)
    (hGF : gfLo ≤ gfHi) (hD : d ≤ dFirst) :
    gfScaled gfLo gfHi dFirst 0 = gfHi * dFirst ∧
    gfScaled gfLo gfHi dFirst dFirst = gfLo * dFirst ∧
    gfLo * dFirst ≤ gfScaled gfLo gfHi dFirst d ∧
    gfScaled gfLo gfHi dFirst d ≤ gfHi * dFirst := by
  have h1 : gfHi * dFirst = (gfHi - gfLo) * dFirst + gfLo * dFirst := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hGF]
  have h2 : (gfHi - gfLo) * d ≤ (gfHi - gfLo) * dFirst := Nat.mul_le_mul_left (gfHi - gfLo) hD
  refine ⟨by simp [gfScaled], ?_, ?_, ?_⟩
  · dsimp [gfScaled]; omega
  · dsimp [gfScaled]; omega
  · dsimp [gfScaled]; omega

theorem dive_grad_kernel :
    gfScaled 30 85 100 0 = 8500 ∧ gfScaled 30 85 100 100 = 3000 := by
  exact ⟨rfl, rfl⟩

#print axioms dive_grad_factor
#print axioms dive_grad_kernel
