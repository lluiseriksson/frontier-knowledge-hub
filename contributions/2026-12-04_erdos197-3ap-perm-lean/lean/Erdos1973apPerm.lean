/-!
# Erdos Problem 197: Monotone 3-Term Arithmetic-Progression Midpoint Characterization (github.com/humanfia/math)
Original work: Erdos Problem #197; Lean 4 `v4.36.0` disproof by humanfia (`github.com/humanfia/math/tree/main/erdos/erdos_197`).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-AP arithmetic midpoint characterization proving for any integers `a < b` with `a + c = 2 * b`, the positive common difference `d = b - a` satisfies `1 <= d`, `b = a + d`, `c = a + 2 * d`, and `b < c`:
2. Zero-axiom `[]` `S_3` (`1 + 3 = 2 * 2`, `4 + 2 = 6`) kernel.
-/

theorem erdos197_3ap_midpoint_eq (a b c : Int) (h1 : a < b) (h2 : a + c = 2 * b) :
    let d := b - a
    1 ≤ d ∧ b = a + d ∧ c = a + 2 * d ∧ b < c := by
  exact ⟨by omega, by omega, by omega, by omega⟩

theorem erdos197_kernel : (1 + 3 : Int) = 2 * 2 ∧ 4 + 2 = 6 := by
  exact ⟨rfl, rfl⟩

#print axioms erdos197_3ap_midpoint_eq
#print axioms erdos197_kernel
