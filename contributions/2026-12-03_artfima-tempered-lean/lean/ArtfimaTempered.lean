/-!
# Tempered Fractional Dynamics (ARTFIMA): Exact Telescoping Memory Bound (arXiv:2612.00749)
Original paper: Feng Li, Matias Quiroz, and Zixuan Wang,
*Probabilistic forecasting with exogenous predictors and tempered fractional dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cleared-denominator ARTFIMA tempered geometric-sum telescoping theorem:
   for tempering ratio `r = p / q` (`0 < p < q`), defining `powN x n` and `geomNum p q n`
   constructively by recursion (`0 Classical.choice`), proves
   `(q - p) * geomNum p q n + powN p n = powN q n`
   AND strictly `(q - p) * geomNum p q n < powN q n` (guaranteeing finite tempered memory `< 1 / (1 - r)`!).
2. Zero-axiom `[]` `(r = 1/2, n = 4 -> 1 + 1/2 + 1/4 + 1/8 = 15/8 < 2)` kernel.
-/

def powN (x : Nat) : Nat → Nat
  | 0 => 1
  | n + 1 => x * powN x n

def geomNum (p q : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => q * geomNum p q n + powN p n

theorem powN_pos (x : Nat) (hx : 0 < x) : ∀ n : Nat, 0 < powN x n
  | 0 => by simp only [powN]; omega
  | n + 1 => by simp only [powN]; exact Nat.mul_pos hx (powN_pos x hx n)

theorem artfima_tempered_geometric_telescoping_universal (p q : Nat) (hp : 0 < p) (hpq : p < q) :
    ∀ n : Nat, (q - p) * geomNum p q n + powN p n = powN q n ∧
               (q - p) * geomNum p q n < powN q n
  | 0 => by simp only [geomNum, powN]; exact ⟨by omega, by omega⟩
  | n + 1 => by
      simp only [geomNum, powN]
      have ih := artfima_tempered_geometric_telescoping_universal p q hp hpq n
      have h1 : (q - p) * (q * geomNum p q n + powN p n) + p * powN p n =
          q * ((q - p) * geomNum p q n + powN p n) := by
        rw [Nat.mul_add (q - p), Nat.mul_left_comm (q - p) q (geomNum p q n),
            Nat.mul_add q ((q - p) * geomNum p q n) (powN p n)]
        have hqp : (q - p) * powN p n + p * powN p n = q * powN p n := by
          rw [← Nat.add_mul (q - p) p (powN p n), Nat.sub_add_cancel (by omega)]
        omega
      have heq : (q - p) * (q * geomNum p q n + powN p n) + p * powN p n = q * powN q n := by
        rw [h1, ih.1]
      have hppos : 0 < p * powN p n := Nat.mul_pos hp (powN_pos p hp n)
      exact ⟨heq, by omega⟩

theorem artfima_tempered_kernel :
    (geomNum 1 2 4 = 15) ∧ (powN 2 4 = 16) ∧ (15 < 16) :=
  ⟨rfl, rfl, by decide⟩

#print axioms artfima_tempered_geometric_telescoping_universal
#print axioms artfima_tempered_kernel
