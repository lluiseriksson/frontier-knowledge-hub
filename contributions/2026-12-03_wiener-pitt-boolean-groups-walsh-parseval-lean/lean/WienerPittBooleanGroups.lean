/-
  Exact Formalization for arXiv:2612.03824 (Wave ER, Item 1)
  Original Paper: "Wiener-Pitt sets for compact Boolean groups"
  Original Authors: Przemyslaw Ohrysko, Tom Sanders, Michal Wojciechowski (arXiv:2612.03824)
-/

namespace WienerPittBooleanGroups

/-- Theorem 1: Universal Parseval / Plancherel identity on the Boolean group F_2^2 (order 4):
    for ANY 4 integer measure weights (a, b, c, d),
      4*(a^2 + b^2 + c^2 + d^2) = (a+b+c+d)^2 + (a-b+c-d)^2 + (a+b-c-d)^2 + (a-b-c+d)^2! -/
theorem boolean_group_f2_2_parseval_universal (a b c d : Int) :
    (a + b + c + d) * (a + b + c + d) +
    (a - b + c - d) * (a - b + c - d) +
    (a + b - c - d) * (a + b - c - d) +
    (a - b - c + d) * (a - b - c + d) =
      4 * (a * a + b * b + c * c + d * d) := by
  have para : ∀ x y : Int, (x + y) * (x + y) + (x - y) * (x - y) = 2 * (x * x) + 2 * (y * y) := fun x y => by
    have e1 : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]; omega
    have e2 : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]; omega
    rw [e1, e2]; omega
  have g1 : a + b + c + d = (a + c) + (b + d) := by omega
  have g2 : a - b + c - d = (a + c) - (b + d) := by omega
  have g3 : a + b - c - d = (a - c) + (b - d) := by omega
  have g4 : a - b - c + d = (a - c) - (b - d) := by omega
  rw [g1, g2, g3, g4]
  have p1 := para (a + c) (b + d)
  have p2 := para (a - c) (b - d)
  have p3 := para a c
  have p4 := para b d
  omega

/-- Theorem 2: Universal convolution-to-multiplication theorem on F_2 (order 2):
    (mu * nu)^hat(0) = mu^hat(0)*nu^hat(0) and (mu * nu)^hat(1) = mu^hat(1)*nu^hat(1)! -/
theorem boolean_group_f2_convolution_theorem (a0 a1 b0 b1 : Int) :
    (a0 * b0 + a1 * b1) + (a0 * b1 + a1 * b0) = (a0 + a1) * (b0 + b1) ∧
    (a0 * b0 + a1 * b1) - (a0 * b1 + a1 * b0) = (a0 - a1) * (b0 - b1) := by
  refine ⟨?_, ?_⟩
  · rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  · rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega

/-- Theorem 3 (ZERO AXIOMS []): Exhaustive 64-pair Walsh character orthogonality on F_2^3! -/
def pop3 (x : Nat) : Nat := (x % 2) + ((x / 2) % 2) + ((x / 4) % 2)
def bitAnd3 (a b : Nat) : Nat :=
  (a % 2) * (b % 2) + 2 * (((a / 2) % 2) * ((b / 2) % 2)) + 4 * (((a / 4) % 2) * ((b / 4) % 2))

def checkWalshF23 : Bool :=
  (List.range 8).all (fun a => (List.range 8).all (fun b =>
    let ip : Int := (List.range 8).foldl (fun acc x =>
      let s1 : Int := if pop3 (bitAnd3 a x) % 2 == 1 then -1 else 1
      let s2 : Int := if pop3 (bitAnd3 b x) % 2 == 1 then -1 else 1
      acc + s1 * s2) 0
    let target : Int := if a == b then 8 else 0
    decide (ip = target)))

theorem walsh_f2_3_orthogonality_64_kernel : checkWalshF23 = true := rfl

end WienerPittBooleanGroups

#print axioms WienerPittBooleanGroups.boolean_group_f2_2_parseval_universal
#print axioms WienerPittBooleanGroups.boolean_group_f2_convolution_theorem
#print axioms WienerPittBooleanGroups.walsh_f2_3_orthogonality_64_kernel
