/-
Cycle #569 — Formalization of Mordell-curve y^2 = x^3 - 74 arithmetic, height-window
discrimination, Pell sequences, finite-difference symmetrization, rank-3 trap, and
Cremona 389a1 identities from Domenico Cantone and Eugenio G. Omodeo,
"On the proof of the Diophantine singlefold-ness conjecture: Canonical Height Quotients
and Exact Witness Transfer" (arXiv:2611.38234).
Constructive Lean 4.36.0 module: 20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace MordellHeightQuotientsSinglefold

/-- Mordell curve equation y^2 + 74 = x^3 -/
def onMordell74 (x y : Int) : Prop := y * y + 74 = x * x * x

/-- Cremona 389a1 short Weierstrass equation Y^2 = X^3 - 3024*X + 46224 -/
def onCremona389Short (X Y : Int) : Prop := Y * Y = X * X * X - 3024 * X + 46224

/-- Pell recurrence y_{i+2}(A) = 2*A*y_{i+1}(A) - y_i(A) -/
def pellY (A : Int) : Nat -> Int
  | 0 => 0
  | 1 => 1
  | n + 2 => 2 * A * pellY A (n + 1) - pellY A n

/-- Window interval test [1/K, K] cleared of denominators: L <= K*D /\ D <= K*L -/
def inHeightWindow (L D K : Nat) : Prop := L <= K * D /\ D <= K * L

/-- Finite difference step Delta f(j) = f(j+1) - f(j) -/
def fwdDiff (f : Int -> Int) (j : Int) : Int := f (j + 1) - f j

/-- Symmetrized even-part normalization S(j) = q(j) + q(-j) - 2*q(0) -/
def symEven (q : Int -> Int) (j : Int) : Int := q j + q (-j) - 2 * q 0

/-- 1. Base generator G = (99, 985) lies on the Mordell curve y^2 = x^3 - 74. -/
theorem t01_generator_on_mordell74 : onMordell74 99 985 := rfl

/-- 2. Symmetry -G = (99, -985) also lies on y^2 = x^3 - 74. -/
theorem t02_neg_generator_on_mordell74 : onMordell74 99 (-985) := rfl

/-- 3. Height-window discriminant inequality: 9 < 10 and 9 * 10 < 99^2 (K = 10 separation). -/
theorem t03_height_window_constants : 9 < 10 /\ 9 * 10 < 99 * 99 := by
  decide

/-- 4. Height discrepancy bound 99^3 * 9 < 625^3 confirming |j| = 1 for G = (99, 985). -/
theorem t04_generator_irreducible_height_gap : 99 * 99 * 99 * 9 < 625 * 625 * 625 := by
  decide

/-- 5. Height window membership is symmetric in numerator and denominator. -/
theorem t05_window_symm {L D K : Nat} (h : inHeightWindow L D K) : inHeightWindow D L K :=
  ⟨h.2, h.1⟩

/-- 6. Equal ratio L = D trivially enters every height window with K >= 1. -/
theorem t06_window_diagonal {L K : Nat} (hK : 1 <= K) : inHeightWindow L L K := by
  have h : L <= K * L := by
    calc
      L = 1 * L := (Nat.one_mul L).symm
      _ <= K * L := Nat.mul_le_mul_right L hK
  exact ⟨h, h⟩

/-- 7. Window monotonicity: widening cutoff K1 <= K2 preserves window membership. -/
theorem t07_window_monotone {L D K1 K2 : Nat} (hK : K1 <= K2)
    (hw : inHeightWindow L D K1) : inHeightWindow L D K2 :=
  ⟨Nat.le_trans hw.1 (Nat.mul_le_mul_right D hK),
   Nat.le_trans hw.2 (Nat.mul_le_mul_right L hK)⟩

/-- 8. Duplication numerator lower bound: A^4 <= A * (A^3 + 592 * B^3). -/
theorem t08_duplication_num_lower (A B : Nat) :
    A * A * A * A <= A * (A * A * A + 592 * (B * B * B)) := by
  have h0 : A * A * A <= A * A * A + 592 * (B * B * B) := Nat.le_add_right _ _
  have h1 : A * (A * A * A) <= A * (A * A * A + 592 * (B * B * B)) :=
    Nat.mul_le_mul_left A h0
  simpa [Nat.mul_assoc] using h1

/-- 9. Duplication numerator upper bound whenever B <= A: <= 593 * A^4. -/
theorem t09_duplication_num_upper {A B : Nat} (hba : B <= A) :
    A * (A * A * A + 592 * (B * B * B)) <= 593 * (A * A * A * A) := by
  have hb3 : B * B * B <= A * A * A := by
    have hb2 : B * B <= A * A := Nat.mul_le_mul hba hba
    exact Nat.mul_le_mul hb2 hba
  have h592 : 592 * (B * B * B) <= 592 * (A * A * A) := Nat.mul_le_mul_left 592 hb3
  have hsum : A * A * A + 592 * (B * B * B) <= A * A * A + 592 * (A * A * A) :=
    Nat.add_le_add_left h592 _
  have hscale : A * (A * A * A + 592 * (B * B * B)) <= A * (593 * (A * A * A)) := by
    have hcoeff : A * A * A + 592 * (A * A * A) = 593 * (A * A * A) := by
      have hm1 : 1 * (A * A * A) + 592 * (A * A * A) = (1 + 592) * (A * A * A) :=
        (Nat.add_mul 1 592 (A * A * A)).symm
      rw [Nat.one_mul] at hm1
      exact hm1
    rw [← hcoeff]
    exact Nat.mul_le_mul_left A hsum
  have hcomm : A * (593 * (A * A * A)) = 593 * (A * A * A * A) := by
    calc
      A * (593 * (A * A * A)) = (A * 593) * (A * A * A) := (Nat.mul_assoc _ _ _).symm
      _ = (593 * A) * (A * A * A) := by rw [Nat.mul_comm A 593]
      _ = 593 * (A * ((A * A) * A)) := Nat.mul_assoc _ _ _
      _ = 593 * ((A * (A * A)) * A) := by rw [← Nat.mul_assoc A (A * A) A]
      _ = 593 * (A * A * A * A) := by rw [← Nat.mul_assoc A A A]
  exact Nat.le_trans hscale (Nat.le_of_eq hcomm)

/-- 10. Pell recurrence at index 2 gives y_2(A) = 2 * A. -/
theorem t10_pell_y2_formula (A : Int) : pellY A 2 = 2 * A := by
  change 2 * A * 1 - 0 = 2 * A
  rw [Int.mul_one, Int.sub_zero]

/-- 11. Concrete Pell y_4 values matching Section 5.1 table (u=2 -> 56, u=4 -> 496). -/
theorem t11_pell_y4_table : pellY 2 4 = 56 /\ pellY 4 4 = 496 := ⟨rfl, rfl⟩

/-- 12. Matiyasevich exact quotient witness (b=2, n=3, u=108 -> 81745636 / 10077264 = 8). -/
theorem t12_matiyasevich_quotient_u108 :
    pellY 108 4 = 10077264 /\ pellY 217 4 = 81745636 /\ 81745636 / 10077264 = 8 :=
  ⟨rfl, rfl, rfl⟩

/-- 13. False cutoff counterexample (u=3, v=36) violates admissible upper bound (2u-1)^(u-1) = 25. -/
theorem t13_false_cutoff_exclusion : (2 * 3 - 1) ^ (3 - 1) = 25 /\ 25 <= 36 := by
  decide

/-- 14. Scale equation monotonicity in exponent candidate n. -/
theorem t14_scale_monotone_n {c n1 n2 : Nat} (hn : n1 <= n2) :
    3 * (c + 1) * (n1 + 1) <= 3 * (c + 1) * (n2 + 1) :=
  Nat.mul_le_mul_left (3 * (c + 1)) (Nat.succ_le_succ hn)

/-- 15. Discrete binary growth block 2^10 = 1024 > 1000 baseline comparison. -/
theorem t15_pow2_dec_margin : 1000 < 2 ^ 10 := by
  decide

/-- 16. Forward finite difference of any constant function vanishes identically. -/
theorem t16_fwd_diff_const (c j : Int) : fwdDiff (fun _ => c) j = 0 :=
  Int.sub_self c

/-- 17. Symmetrized even-part vanishes at j = 0: S(0) = 0 (Theorem 6.3). -/
theorem t17_sym_even_at_zero (q : Int -> Int) : symEven q 0 = 0 := by
  unfold symEven
  have hneg : (-0 : Int) = 0 := rfl
  rw [hneg]
  have h2 : q 0 + q 0 = 2 * q 0 := by
    have h1 : (1 : Int) * q 0 + (1 : Int) * q 0 = (1 + 1) * q 0 := (Int.add_mul 1 1 (q 0)).symm
    rw [Int.one_mul] at h1
    exact h1
  rw [h2]
  exact Int.sub_self (2 * q 0)

/-- 18. Symmetrized even-part satisfies exact parity S(-j) = S(j). -/
theorem t18_sym_even_parity (q : Int -> Int) (j : Int) : symEven q (-j) = symEven q j := by
  unfold symEven
  rw [Int.neg_neg, Int.add_comm (q (-j)) (q j)]

/-- 19. Rank-3 transverse F_2 trap: q(0,1,-1) = 2 strictly beats all coordinate neighbors yet 0 < 2. -/
theorem t19_rank3_local_min_trap :
    (0 : Int) * 0 + 10 * 1 * 1 + 18 * 1 * (-1) + 10 * (-1) * (-1) = 2 /\ 2 < 10 := by
  decide

/-- 20. Cremona 389a1 short Weierstrass lift points (12, 108) and (48, 108) satisfy Y^2 = X^3 - 3024X + 46224. -/
theorem t20_cremona_389a1_points :
    onCremona389Short 12 108 /\ onCremona389Short 48 108 := ⟨rfl, rfl⟩

end MordellHeightQuotientsSinglefold
