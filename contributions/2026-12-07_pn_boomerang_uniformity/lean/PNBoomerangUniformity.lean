namespace PNBoomerangUniformity

/-- Legendre character mod 7 on `{0..6}` (`0` -> `0`, square -> `1`, non-square -> `-1`). -/
def chi7 (x : Nat) : Int :=
  match x % 7 with
  | 0 => 0
  | 1 => 1
  | 2 => 1
  | 4 => 1
  | _ => -1

/-- `F(x) = x^2 * (1 + chi(x)) mod 7` (`BU_theorem`, `DU_theorem`). -/
def fn7 (x : Nat) : Nat :=
  Int.toNat (((Int.ofNat ((x * x) % 7)) * (1 + chi7 x)) % 7)

/-- Even property check (`f(-x) = f(x) mod q`). -/
def sqMod (q x : Nat) : Nat := (x * x) % q

/-- Count solutions `(x, y)` in `{0..6}^2` of `F(x) - F(y) == b (mod 7)` and shifted by `a`. -/
def buCount7 (a b : Nat) : Nat :=
  let rec loopX : Nat -> Nat
    | 0 => 0
    | k + 1 =>
        let rec loopY : Nat -> Nat
          | 0 => 0
          | j + 1 =>
              let fx := fn7 k
              let fy := fn7 j
              let fxa := fn7 (k + a)
              let fya := fn7 (j + a)
              let c1 := (fx + 7 - fy) % 7 == b % 7
              let c2 := (fxa + 7 - fya) % 7 == b % 7
              (if c1 && c2 then 1 else 0) + loopY j
        loopY 7 + loopX k
  loopX 7

/-- Differential uniformity count `#{x in Z_7 : F(x + a) - F(x) = b mod 7}`. -/
def duCount7 (a b : Nat) : Nat :=
  let rec loopX : Nat -> Nat
    | 0 => 0
    | k + 1 =>
        let d := (fn7 (k + a) + 7 - fn7 k) % 7
        (if d == b % 7 then 1 else 0) + loopX k
  loopX 7

theorem sqMod_even_sub (q x : Nat) (hx : x <= q) :
    sqMod q (q - x) = sqMod q x := by
  change ((q - x) * (q - x)) % q = (x * x) % q
  have h1 : (q - x) + x = q := Nat.sub_add_cancel hx
  have hmul : (q - x) * q = (q - x) * ((q - x) + x) := by rw [h1]
  have hx2 : x * q = x * ((q - x) + x) := by rw [h1]
  have hdiff : ((q - x) * (q - x) + x * q) % q = (x * x + (q - x) * q) % q := by
    rw [hmul, hx2, Nat.left_distrib (q - x) (q - x) x, Nat.left_distrib x (q - x) x]
    rw [Nat.mul_comm x (q - x)]
    rw [Nat.add_comm ((q - x) * (q - x)) ((q - x) * x + x * x)]
    rw [Nat.add_comm ((q - x) * x) (x * x), Nat.add_assoc (x * x) ((q - x) * x) ((q - x) * (q - x))]
    rw [Nat.add_comm ((q - x) * x) ((q - x) * (q - x))]
  rw [Nat.add_mul_mod_self_right, Nat.add_mul_mod_self_right] at hdiff
  exact hdiff

theorem sqMod_zero (q : Nat) : sqMod q 0 = 0 := by
  change (0 * 0) % q = 0
  rw [Nat.zero_mul, Nat.zero_mod]

theorem chi7_period (x : Nat) : chi7 (x + 7) = chi7 x := by
  change (match (x + 7) % 7 with | 0 => 0 | 1 => 1 | 2 => 1 | 4 => 1 | _ => -1) =
    (match x % 7 with | 0 => 0 | 1 => 1 | 2 => 1 | 4 => 1 | _ => -1)
  rw [Nat.add_mod_right]

theorem chi7_non_square_zero (x : Nat) (h : chi7 x = -1) : 1 + chi7 x = 0 := by
  rw [h]
  decide

theorem chi7_square_two (x : Nat) (h : chi7 x = 1) : 1 + chi7 x = 2 := by
  rw [h]
  decide

theorem s00_count_7 : (7 - 3) / 4 = 1 := by decide
theorem s00_count_11 : (11 - 3) / 4 = 2 := by decide
theorem s00_count_19 : (19 - 3) / 4 = 4 := by decide

theorem du_zero_7 : (7 + 1) / 4 = 2 := by decide
theorem du_zero_11 : (11 + 1) / 4 = 3 := by decide

theorem fn7_vanishes_non_squares : fn7 0 = 0 /\ fn7 3 = 0 /\ fn7 5 = 0 /\ fn7 6 = 0 := by
  decide

theorem fn7_squares_nonzero : fn7 1 = 2 /\ fn7 2 = 1 /\ fn7 4 = 4 := by
  decide

theorem du7_a1_zero_eq_two : duCount7 1 0 = 2 := by decide
theorem du7_a1_b1_le_two : duCount7 1 1 <= 2 := by decide
theorem du7_a1_b2_le_two : duCount7 1 2 <= 2 := by decide
theorem du7_a2_zero_eq_two : duCount7 2 0 = 2 := by decide
theorem du7_a3_b3_le_two : duCount7 3 3 <= 2 := by decide

theorem bu7_a1_b1_le_two : buCount7 1 1 <= 2 := by decide
theorem bu7_a1_b2_le_two : buCount7 1 2 <= 2 := by decide
theorem bu7_a2_b4_le_two : buCount7 2 4 <= 2 := by decide

end PNBoomerangUniformity
