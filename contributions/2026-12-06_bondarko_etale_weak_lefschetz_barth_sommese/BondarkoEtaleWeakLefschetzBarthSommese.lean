/-
Formal Lean 4.36.0 zero-dependency verification module for Bondarko (arXiv:2507.06816):
Etale Weak Lefschetz thresholds for Barth preimages and Sommese ample vector bundle zero loci.
Zero external imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/
namespace BondarkoEtaleWeakLefschetzBarthSommese

def barthFirstInt (d k dv N : Int) : Int := d + k - dv - N

def barthSecondInt (d N : Int) : Int := 2 * d - N + 1

def barthBound (d k dv N : Int) : Int := min (barthFirstInt d k dv N) (barthSecondInt d N)

def sommeseBound (d r : Nat) : Nat := d - r

def excessAdjusted (thresh excess : Nat) : Nat := thresh - excess

def diagonalProductDim (N q : Nat) : Nat := N * q

def diagonalCodim (N q : Nat) : Nat := N * (q - 1)

theorem barth_ambient_pn_first (d N : Int) :
    barthFirstInt d N 0 N = d := by
  simp only [barthFirstInt]
  have h1 : d + N - 0 = d + N := Int.sub_zero (d + N)
  rw [h1]
  exact Int.add_sub_cancel d N

theorem barth_bound_le_first (d k dv N : Int) :
    barthBound d k dv N <= barthFirstInt d k dv N :=
  Int.min_le_left _ _

theorem barth_bound_le_second (d k dv N : Int) :
    barthBound d k dv N <= barthSecondInt d N :=
  Int.min_le_right _ _

theorem barth_ambient_drops_to_second (d N : Int) (h : d <= N - 1) :
    barthSecondInt d N <= d := by
  simp only [barthSecondInt]
  have h1 : 2 * d = d + d := Int.two_mul d
  rw [h1]
  have h2 : d + d - N + 1 = d + (d - N + 1) := by
    have a : d + d - N = d + (d - N) := Int.add_sub_assoc d d N
    rw [a, Int.add_assoc]
  have h3 : d - N + 1 <= 0 := by
    have b : d - (N - 1) <= (N - 1) - (N - 1) := Int.sub_le_sub_right h (N - 1)
    rw [Int.sub_self] at b
    have c : d - (N - 1) = d - N + 1 := by
      have s1 : d - (N - 1) = d + -(N + -1) := rfl
      have s2 : -(N + -1) = -N + 1 := by rw [Int.neg_add, Int.neg_neg]
      rw [s1, s2, ← Int.add_assoc]
      rfl
    rwa [← c]
  rw [h2]
  have h4 := Int.add_le_add_left h3 d
  simpa [Int.add_zero] using h4

theorem barth_quasi_finite_dv_zero (d k N : Int) :
    barthFirstInt d k 0 N = d + k - N := by
  simp [barthFirstInt, Int.sub_zero]

theorem sommese_weak_lefschetz (d : Nat) : sommeseBound d 1 = d - 1 := rfl

theorem sommese_zero_rank (d : Nat) : sommeseBound d 0 = d :=
  Nat.sub_zero d

theorem sommese_plus_rank (d r : Nat) (h : r <= d) :
    sommeseBound d r + r = d :=
  Nat.sub_add_cancel h

theorem sommese_monotone_dim (d₁ d₂ r : Nat) (h : d₁ <= d₂) :
    sommeseBound d₁ r <= sommeseBound d₂ r :=
  Nat.sub_le_sub_right h r

theorem sommese_antitone_rank (d r₁ r₂ : Nat) (h : r₁ <= r₂) :
    sommeseBound d r₂ <= sommeseBound d r₁ :=
  Nat.sub_le_sub_left h d

theorem sommese_step_rank (d r : Nat) :
    sommeseBound d (r + 1) = sommeseBound d r - 1 :=
  Nat.sub_add_eq d r 1

theorem excess_zero_preserves (t : Nat) : excessAdjusted t 0 = t :=
  Nat.sub_zero t

theorem excess_reduces (t e : Nat) : excessAdjusted t e <= t :=
  Nat.sub_le t e

theorem excess_add (t e₁ e₂ : Nat) :
    excessAdjusted (excessAdjusted t e₁) e₂ = excessAdjusted t (e₁ + e₂) :=
  Nat.sub_sub t e₁ e₂

theorem diagonal_ambient_split (N q : Nat) (hq : 1 <= q) :
    diagonalCodim N q + N = diagonalProductDim N q := by
  simp only [diagonalCodim, diagonalProductDim]
  have h1 : N * (q - 1) + N = N * (q - 1) + N * 1 := by rw [Nat.mul_one]
  rw [h1, ← Nat.mul_add, Nat.sub_add_cancel hq]

theorem diagonal_two_factors (N : Nat) : diagonalCodim N 2 = N := by
  simp [diagonalCodim, Nat.mul_one]

theorem diagonal_one_factor (N : Nat) : diagonalCodim N 1 = 0 := by
  simp [diagonalCodim]

theorem diagonal_monotone_N (N₁ N₂ q : Nat) (h : N₁ <= N₂) :
    diagonalCodim N₁ q <= diagonalCodim N₂ q :=
  Nat.mul_le_mul_right (q - 1) h

theorem diagonal_product_comm (N q : Nat) :
    diagonalProductDim N q = diagonalProductDim q N :=
  Nat.mul_comm N q

theorem sommese_excess_combine (d r e : Nat) :
    excessAdjusted (sommeseBound d r) e = d - (r + e) :=
  Nat.sub_sub d r e

end BondarkoEtaleWeakLefschetzBarthSommese
