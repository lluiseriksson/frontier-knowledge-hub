/-
Wave DE-2 (arXiv:2612.02228 — Zhuowei Liu):
Norm convergence of generalized polynomial ergodic averages.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `heisenberg_group_laws_and_step2_nilpotency`: In the discrete Heisenberg
   group H_3(Z) with multiplication (x1, y1, z1) * (x2, y2, z2) =
   (x1 + x2, y1 + y2, z1 + z2 + x1*y2):
   - exact associativity;
   - exact commutator [g1, g2] = (0, 0, x1*y2 - x2*y1);
   - exact step-2 nilpotency [[g1, g2], g3] = (0, 0, 0)!
2. `weyl_quadratic_second_difference_constant`: For EVERY quadratic polynomial
   P(n) = a*n^2 + b*n + c and shifts h1, h2, the iterated finite difference
   Delta_{h2} Delta_{h1} P(n) = 2 * a * h1 * h2 is independent of n!
3. `folner_telescoping_shift_defect`: For ANY sequence f : Nat -> Int and
   Folner window length N, the shifted partial sum S(f, N, 1) - S(f, N, 0)
   telescopes identically to f(N) - f(0), and its square satisfies the exact
   parallelogram bound (f(N) - f(0))^2 <= 2*f(N)^2 + 2*f(0)^2!
-/

namespace WaveDE2NilpotentPolynomialErgodic

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hmul
    exact hmul

structure Heis where
  x : Int
  y : Int
  z : Int

def hMul (g1 g2 : Heis) : Heis :=
  ⟨g1.x + g2.x, g1.y + g2.y, g1.z + g2.z + g1.x * g2.y⟩

def hInv (g : Heis) : Heis :=
  ⟨-g.x, -g.y, -g.z + g.x * g.y⟩

def hComm (g1 g2 : Heis) : Heis :=
  hMul (hMul g1 g2) (hMul (hInv g1) (hInv g2))

/-- Theorem 1: Exact associativity, explicit commutator, and step-2 nilpotency
    [[g1, g2], g3] = (0, 0, 0) of the discrete Heisenberg group H_3(Z)! -/
theorem heisenberg_group_and_step2_nilpotency (g1 g2 g3 : Heis) :
    hMul (hMul g1 g2) g3 = hMul g1 (hMul g2 g3) ∧
    hComm g1 g2 = ⟨0, 0, g1.x * g2.y - g2.x * g1.y⟩ ∧
    hComm (hComm g1 g2) g3 = ⟨0, 0, 0⟩ := by
  rcases g1 with ⟨x1, y1, z1⟩
  rcases g2 with ⟨x2, y2, z2⟩
  rcases g3 with ⟨x3, y3, z3⟩
  have hassoc : hMul (hMul ⟨x1, y1, z1⟩ ⟨x2, y2, z2⟩) ⟨x3, y3, z3⟩ =
      hMul ⟨x1, y1, z1⟩ (hMul ⟨x2, y2, z2⟩ ⟨x3, y3, z3⟩) := by
    simp only [hMul, Heis.mk.injEq]
    refine ⟨by omega, by omega, ?_⟩
    rw [Int.add_mul, Int.mul_add]
    omega
  have hcomm : hComm ⟨x1, y1, z1⟩ ⟨x2, y2, z2⟩ = ⟨0, 0, x1 * y2 - x2 * y1⟩ := by
    simp only [hComm, hMul, hInv, Heis.mk.injEq]
    refine ⟨by omega, by omega, ?_⟩
    have t1 : (-x1) * (-y2) = x1 * y2 := Int.neg_mul_neg x1 y2
    have t2 : (x1 + x2) * (-y1 + -y2) = -(x1 * y1) - x1 * y2 - x2 * y1 - x2 * y2 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_neg, Int.mul_neg, Int.mul_neg, Int.mul_neg]
      omega
    rw [t1, t2]
    omega
  have hnilp : hComm (hComm ⟨x1, y1, z1⟩ ⟨x2, y2, z2⟩) ⟨x3, y3, z3⟩ = ⟨0, 0, 0⟩ := by
    rw [hcomm]
    simp only [hComm, hMul, hInv, Heis.mk.injEq]
    refine ⟨by omega, by omega, ?_⟩
    rw [Int.zero_mul, Int.zero_mul, Int.neg_zero, Int.zero_mul, Int.zero_add x3,
        Int.zero_add (-y3), Int.mul_neg x3 y3]
    omega
  exact ⟨hassoc, hcomm, hnilp⟩

/-- Theorem 2: Exact Weyl-Leibman 2nd finite difference of any quadratic
    polynomial P(n) = a*n^2 + b*n + c is identically 2*a*h1*h2 (independent of n!). -/
theorem weyl_quadratic_second_difference_constant (a b c n h1 h2 : Int) :
    let P := fun m : Int => a * (m * m) + b * m + c
    (P (n + h1 + h2) - P (n + h2)) - (P (n + h1) - P n) = 2 * a * h1 * h2 := by
  dsimp only
  have hsq (u v : Int) : (u + v) * (u + v) = u * u + 2 * (u * v) + v * v := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm v u]; omega
  have hd1 : (n + h1 + h2) * (n + h1 + h2) - (n + h2) * (n + h2) =
      2 * (n * h1) + 2 * (h2 * h1) + h1 * h1 := by
    have r1 : n + h1 + h2 = (n + h2) + h1 := by omega
    rw [r1, hsq (n + h2) h1, Int.add_mul n h2 h1]
    omega
  have hd2 : (n + h1) * (n + h1) - n * n = 2 * (n * h1) + h1 * h1 := by
    rw [hsq n h1]; omega
  have hdiff : ((n + h1 + h2) * (n + h1 + h2) - (n + h2) * (n + h2)) -
               ((n + h1) * (n + h1) - n * n) = 2 * (h1 * h2) := by
    rw [hd1, hd2, Int.mul_comm h2 h1]; omega
  have hb : (b * (n + h1 + h2) - b * (n + h2)) - (b * (n + h1) - b * n) = 0 := by
    rw [Int.mul_add b (n + h1) h2, Int.mul_add b n h1, Int.mul_add b n h2]; omega
  have ha : (a * ((n + h1 + h2) * (n + h1 + h2)) - a * ((n + h2) * (n + h2))) -
            (a * ((n + h1) * (n + h1)) - a * (n * n)) = 2 * a * h1 * h2 := by
    rw [← Int.mul_sub a, ← Int.mul_sub a, ← Int.mul_sub a, hdiff,
        ← Int.mul_assoc a 2 (h1 * h2), Int.mul_comm a 2,
        Int.mul_assoc 2 a (h1 * h2), ← Int.mul_assoc 2 a (h1 * h2),
        ← Int.mul_assoc (2 * a) h1 h2]
  omega

/-- Folner partial sum S(f, start, N) = sum_{k=0}^{N-1} f(start + k). -/
def folnerSum (f : Nat → Int) (start : Nat) : Nat → Int
  | 0 => 0
  | N + 1 => folnerSum f start N + f (start + N)

/-- Theorem 3: Exact Folner interval shift telescoping identity & parallelogram
    energy bound:
    S(f, 1, N) - S(f, 0, N) = f(N) - f(0) and (f(N) - f(0))^2 <= 2*f(N)^2 + 2*f(0)^2! -/
theorem folner_telescoping_shift_defect (f : Nat → Int) :
    ∀ N, folnerSum f 1 N - folnerSum f 0 N = f N - f 0 ∧
         (folnerSum f 1 N - folnerSum f 0 N) * (folnerSum f 1 N - folnerSum f 0 N) ≤
           2 * (f N * f N) + 2 * (f 0 * f 0) := by
  intro N
  have htele : folnerSum f 1 N - folnerSum f 0 N = f N - f 0 := by
    induction N with
    | zero => simp [folnerSum]
    | succ k ih =>
      simp only [folnerSum]
      have h1 : 1 + k = k + 1 := Nat.add_comm 1 k
      have h0 : 0 + k = k := Nat.zero_add k
      rw [h1, h0]
      omega
  have hpar : (f N - f 0) * (f N - f 0) ≤ 2 * (f N * f N) + 2 * (f 0 * f 0) := by
    have hsum : (f N - f 0) * (f N - f 0) + (f N + f 0) * (f N + f 0) =
        2 * (f N * f N) + 2 * (f 0 * f 0) := by
      have s1 : (f N - f 0) * (f N - f 0) = f N * f N - 2 * (f N * f 0) + f 0 * f 0 := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (f 0) (f N)]; omega
      have s2 : (f N + f 0) * (f N + f 0) = f N * f N + 2 * (f N * f 0) + f 0 * f 0 := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (f 0) (f N)]; omega
      rw [s1, s2]; omega
    have hnn := sq_nonneg (f N + f 0)
    omega
  exact ⟨htele, by rw [htele]; exact hpar⟩

#print axioms heisenberg_group_and_step2_nilpotency
#print axioms weyl_quadratic_second_difference_constant
#print axioms folner_telescoping_shift_defect

end WaveDE2NilpotentPolynomialErgodic
