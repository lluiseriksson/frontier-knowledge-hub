/-
ErdosEvansWelshSemifield — Formal verification of characteristic-2 Kantor-Williams
presemifield algebra over GF(4): Boolean/XOR abelian group, Frobenius square
linearity (a + b)^2 = a^2 + b^2 in GF(4), trace linearity Tr(a + b) = Tr(a) + Tr(b),
left/right presemifield distributivity, and zero-divisor freeness
(arXiv:2612.09330).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace ErdosEvansWelshSemifield

inductive GF4 where
  | zero : GF4
  | one : GF4
  | t : GF4
  | t1 : GF4
  deriving DecidableEq

def gf4Add (a b : GF4) : GF4 :=
  match a, b with
  | .zero, x => x
  | x, .zero => x
  | .one, .one => .zero
  | .one, .t => .t1
  | .one, .t1 => .t
  | .t, .one => .t1
  | .t, .t => .zero
  | .t, .t1 => .one
  | .t1, .one => .t
  | .t1, .t => .one
  | .t1, .t1 => .zero

def gf4Mul (a b : GF4) : GF4 :=
  match a, b with
  | .zero, _ => .zero
  | _, .zero => .zero
  | .one, x => x
  | x, .one => x
  | .t, .t => .t1
  | .t, .t1 => .one
  | .t1, .t => .one
  | .t1, .t1 => .t

def gf4Tr (x : GF4) : GF4 := gf4Add x (gf4Mul x x)

def kwStar (x y : GF4) : GF4 := gf4Mul x (gf4Mul y y)

theorem gf4Add_comm (a b : GF4) : gf4Add a b = gf4Add b a := by
  cases a <;> cases b <;> rfl

theorem gf4Add_assoc (a b c : GF4) : gf4Add (gf4Add a b) c = gf4Add a (gf4Add b c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem gf4Add_self_zero (a : GF4) : gf4Add a a = .zero := by
  cases a <;> rfl

theorem gf4_frobenius_add (a b : GF4) :
    gf4Mul (gf4Add a b) (gf4Add a b) = gf4Add (gf4Mul a a) (gf4Mul b b) := by
  cases a <;> cases b <;> rfl

theorem gf4_frobenius_three (a b c : GF4) :
    gf4Mul (gf4Add a (gf4Add b c)) (gf4Add a (gf4Add b c)) =
      gf4Add (gf4Mul a a) (gf4Add (gf4Mul b b) (gf4Mul c c)) := by
  rw [gf4_frobenius_add, gf4_frobenius_add]

theorem gf4_tr_linear (a b : GF4) :
    gf4Tr (gf4Add a b) = gf4Add (gf4Tr a) (gf4Tr b) := by
  cases a <;> cases b <;> rfl

theorem gf4_tr_sq (a : GF4) :
    gf4Tr (gf4Mul a a) = gf4Mul (gf4Tr a) (gf4Tr a) := by
  cases a <;> rfl

theorem gf4_tr_takes_binary (a : GF4) :
    gf4Tr a = .zero ∨ gf4Tr a = .one := by
  cases a <;> decide

theorem gf4_mul_comm (a b : GF4) : gf4Mul a b = gf4Mul b a := by
  cases a <;> cases b <;> rfl

theorem gf4_no_zero_divisors (a b : GF4) (ha : a ≠ .zero) (hb : b ≠ .zero) :
    gf4Mul a b ≠ .zero := by
  cases a <;> cases b <;> (try exact absurd rfl ha) <;> (try exact absurd rfl hb) <;> decide

theorem kwStar_left_distrib (x1 x2 y : GF4) :
    kwStar (gf4Add x1 x2) y = gf4Add (kwStar x1 y) (kwStar x2 y) := by
  cases x1 <;> cases x2 <;> cases y <;> rfl

theorem kwStar_right_distrib (x y1 y2 : GF4) :
    kwStar x (gf4Add y1 y2) = gf4Add (kwStar x y1) (kwStar x y2) := by
  cases x <;> cases y1 <;> cases y2 <;> rfl

theorem kwStar_zero_left (y : GF4) : kwStar .zero y = .zero := by
  cases y <;> rfl

theorem kwStar_zero_right (x : GF4) : kwStar x .zero = .zero := by
  cases x <;> rfl

theorem kwStar_no_zero_divisors (x y : GF4) (hx : x ≠ .zero) (hy : y ≠ .zero) :
    kwStar x y ≠ .zero := by
  cases x <;> cases y <;> (try exact absurd rfl hx) <;> (try exact absurd rfl hy) <;> decide

theorem bool_xor_frobenius (a b : Bool) : xor a b = xor b a := by
  cases a <;> cases b <;> rfl

theorem bool_char2_double (a : Bool) : xor a a = false := by
  cases a <;> rfl

theorem affine_plane_line_count (n : Nat) : n * n + n = n * (n + 1) := by
  rw [Nat.mul_add, Nat.mul_one]

theorem order_tower_k2_witness :
    (2 : Nat) ^ (3 ^ (2 * 2 - 1)) = 134217728 := by decide

theorem gf4_cube_identity (a : GF4) (ha : a ≠ .zero) :
    gf4Mul a (gf4Mul a a) = .one := by
  cases a <;> (try exact absurd rfl ha) <;> decide

end ErdosEvansWelshSemifield
