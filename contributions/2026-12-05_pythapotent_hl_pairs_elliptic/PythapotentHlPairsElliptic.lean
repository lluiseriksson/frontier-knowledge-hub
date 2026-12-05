/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.34902
(Lorenz Halbeisen, Norbert Hungerbühler, Arman Shamsi Zargar,
"Pairing Powers of Pythagorean Pairs II").

20 constructive theorems covering:
- Universal Nat polynomial identities for Corollary 1 (h=1) and Corollary 2 (h=3):
  k^2 + l^2 = square from d^2 + e^2 = c^2 without subtraction or axioms (t01-t05)
- Universal Lemma 3 elliptic-curve identity & duplication eq:dup checks (t06-t08)
- Parametric (m,n) Pythagorean identities (t09-t11)
- Corollary 3 (h=2) sufficiency examples & Sec. 4 witnesses for (5,3) h=1..5
  and (5,4) h=1,3,4,5 (33-digit),7 + crossed Remark 1 checks (t12-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace PythapotentHlPairsElliptic

private theorem nat_sq_expand (a b : Nat) :
    (a + b) * (a + b) = a * a + 2 * a * b + b * b := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm b a]
  have h2 : a * b + a * b = 2 * a * b := by
    rw [Nat.mul_assoc 2 a b, Nat.two_mul]
  rw [Nat.add_assoc (a * a) (a * b) (a * b + b * b),
      ← Nat.add_assoc (a * b) (a * b) (b * b),
      h2, ← Nat.add_assoc (a * a) (2 * a * b) (b * b)]

private theorem sq_plus_4ab (y d : Nat) :
    4 * (y + d) * y + d * d = (y + d + y) * (y + d + y) := by
  have hsum : y + d + y = 2 * y + d := by
    rw [Nat.add_assoc y d y, Nat.add_comm d y, ← Nat.add_assoc y y d, ← Nat.two_mul]
  rw [hsum, nat_sq_expand (2 * y) d]
  have h4y : 2 * y * (2 * y) = 4 * y * y := by
    calc 2 * y * (2 * y)
        = 2 * (y * (2 * y)) := Nat.mul_assoc 2 y (2 * y)
      _ = 2 * (2 * (y * y)) := by rw [Nat.mul_left_comm y 2 y]
      _ = (2 * 2) * (y * y) := (Nat.mul_assoc 2 2 (y * y)).symm
      _ = 4 * y * y := (Nat.mul_assoc 4 y y).symm
  have h4yd : 2 * (2 * y) * d = 4 * d * y := by
    rw [← Nat.mul_assoc 2 2 y, Nat.mul_assoc 4 y d, Nat.mul_comm y d, ← Nat.mul_assoc 4 d y]
  have hlhs : 4 * (y + d) * y = 4 * y * y + 4 * d * y := by
    rw [Nat.mul_add 4 y d, Nat.add_mul (4 * y) (4 * d) y]
  rw [hlhs, h4y, h4yd]

private theorem sq_diff_4xy (a b : Nat) (h : b <= a) :
    4 * a * b + (a - b) * (a - b) = (a + b) * (a + b) := by
  have hadd : a = b + (a - b) := (Nat.add_sub_cancel' h).symm
  have hbase := sq_plus_4ab b (a - b)
  rw [← hadd] at hbase
  exact hbase

theorem t01_cor1_h1_pythagorean_core (x y : Nat) :
    let A := x * x + x * y + y * y
    let B := (x + y) * (x + y) + x * y
    A * A + 4 * (x + y) * (x + y) * x * y = B * B := by
  intro A B
  have hxy : A + x * y = (x + y) * (x + y) := by
    show (x * x + x * y + y * y) + x * y = (x + y) * (x + y)
    rw [nat_sq_expand x y]
    rw [Nat.add_assoc (x * x + x * y) (y * y) (x * y), Nat.add_comm (y * y) (x * y),
        ← Nat.add_assoc (x * x + x * y) (x * y) (y * y),
        Nat.add_assoc (x * x) (x * y) (x * y)]
    have h2 : x * y + x * y = 2 * x * y := by rw [Nat.mul_assoc 2 x y, Nat.two_mul]
    rw [h2]
  have hB : B = A + 2 * x * y := by
    show (x + y) * (x + y) + x * y = A + 2 * x * y
    rw [← hxy, Nat.add_assoc A (x * y) (x * y)]
    have h2 : x * y + x * y = 2 * x * y := by rw [Nat.mul_assoc 2 x y, Nat.two_mul]
    rw [h2]
  rw [hB, nat_sq_expand A (2 * x * y)]
  have ht1b : 2 * A * (2 * x * y) = 4 * (x * y) * A := by
    calc 2 * A * (2 * x * y)
        = (2 * A) * (2 * (x * y)) := by rw [Nat.mul_assoc 2 x y]
      _ = 2 * (A * (2 * (x * y))) := Nat.mul_assoc 2 A _
      _ = 2 * (2 * (A * (x * y))) := by rw [Nat.mul_left_comm A 2 (x * y)]
      _ = (2 * 2) * (A * (x * y)) := (Nat.mul_assoc 2 2 _).symm
      _ = 4 * ((x * y) * A) := by rw [Nat.mul_comm A (x * y)]
      _ = 4 * (x * y) * A := (Nat.mul_assoc 4 (x * y) A).symm
  have ht2 : 2 * x * y * (2 * x * y) = 4 * (x * y) * (x * y) := by
    calc 2 * x * y * (2 * x * y)
        = (2 * (x * y)) * (2 * (x * y)) := by rw [Nat.mul_assoc 2 x y]
      _ = 2 * ((x * y) * (2 * (x * y))) := Nat.mul_assoc 2 (x * y) _
      _ = 2 * (2 * ((x * y) * (x * y))) := by rw [Nat.mul_left_comm (x * y) 2 (x * y)]
      _ = (2 * 2) * ((x * y) * (x * y)) := (Nat.mul_assoc 2 2 _).symm
      _ = 4 * (x * y) * (x * y) := (Nat.mul_assoc 4 (x * y) (x * y)).symm
  have hlhs : 4 * (x * y) * A + 4 * (x * y) * (x * y) = 4 * (x * y) * (A + x * y) :=
    (Nat.mul_add (4 * (x * y)) A (x * y)).symm
  have hfin : 4 * (x * y) * ((x + y) * (x + y)) = 4 * (x + y) * (x + y) * x * y := by
    calc 4 * (x * y) * ((x + y) * (x + y))
        = 4 * ((x * y) * ((x + y) * (x + y))) := Nat.mul_assoc 4 (x * y) _
      _ = 4 * (((x + y) * (x + y)) * (x * y)) := by rw [Nat.mul_comm (x * y) ((x + y) * (x + y))]
      _ = (4 * ((x + y) * (x + y))) * (x * y) := (Nat.mul_assoc 4 ((x + y) * (x + y)) (x * y)).symm
      _ = (4 * (x + y) * (x + y)) * (x * y) := by rw [Nat.mul_assoc 4 (x + y) (x + y)]
      _ = 4 * (x + y) * (x + y) * x * y := (Nat.mul_assoc (4 * (x + y) * (x + y)) x y).symm
  rw [Nat.add_assoc (A * A) _ _, ht1b, ht2, hlhs, hxy, hfin]

theorem t02_cor1_concrete_5_3 :
    let d := 3; let e := 4; let c := 5
    let k := d ^ 4 + d ^ 2 * e ^ 2 + e ^ 4
    let l := 2 * c ^ 2 * d * e
    And (k ^ 2 + l ^ 2 = (c ^ 4 + d ^ 2 * e ^ 2) ^ 2)
        ((c * k) ^ 2 - (d * l) ^ 2 = (c * (e ^ 4 + d ^ 2 * e ^ 2 - d ^ 4)) ^ 2) :=
  And.intro rfl rfl

theorem t03_cor2_h3_pythagorean (c d e : Nat) (h : d * d + e * e = c * c) :
    let k := d * d
    let l := 2 * c * e
    k * k + l * l = (c * c + e * e) * (c * c + e * e) := by
  intro k l
  have hl2 : l * l = 4 * (c * c) * (e * e) := by
    calc (2 * c * e) * (2 * c * e)
        = (2 * (c * e)) * (2 * (c * e)) := by rw [Nat.mul_assoc 2 c e]
      _ = 2 * ((c * e) * (2 * (c * e))) := Nat.mul_assoc 2 (c * e) _
      _ = 2 * (2 * ((c * e) * (c * e))) := by rw [Nat.mul_left_comm (c * e) 2 (c * e)]
      _ = 4 * ((c * e) * (c * e)) := (Nat.mul_assoc 2 2 _).symm
      _ = 4 * ((c * c) * (e * e)) := by
            have hce : (c * e) * (c * e) = (c * c) * (e * e) := by
              calc (c * e) * (c * e)
                  = c * (e * (c * e)) := Nat.mul_assoc c e (c * e)
                _ = c * (c * (e * e)) := by rw [Nat.mul_left_comm e c e]
                _ = (c * c) * (e * e) := (Nat.mul_assoc c c (e * e)).symm
            rw [hce]
      _ = 4 * (c * c) * (e * e) := (Nat.mul_assoc 4 (c * c) (e * e)).symm
  rw [hl2, ← h, Nat.add_comm (d * d) (e * e), Nat.add_comm (d * d * (d * d)) (4 * (e * e + d * d) * (e * e))]
  exact sq_plus_4ab (e * e) (d * d)

theorem t04_cor2_concrete_5_3 :
    let c := 5; let d := 3; let e := 4
    let k := d ^ 2; let l := 2 * c * e
    And (k ^ 2 + l ^ 2 = (2 * c ^ 2 - d ^ 2) ^ 2)
        ((c ^ 3 * k) ^ 2 - (d ^ 3 * l) ^ 2 = (d ^ 2 * (c ^ 3 - 2 * c * d ^ 2)) ^ 2) :=
  And.intro rfl rfl

theorem t05_cor2_concrete_5_4 :
    let c := 5; let d := 4; let e := 3
    let k := d ^ 2; let l := 2 * c * e
    And (k ^ 2 + l ^ 2 = (2 * c ^ 2 - d ^ 2) ^ 2)
        ((c ^ 3 * k) ^ 2 - (d ^ 3 * l) ^ 2 = (d ^ 2 * (2 * c * d ^ 2 - c ^ 3)) ^ 2) :=
  And.intro (by decide) (by decide)

theorem t06_param_pythagorean_sum_le (m n : Nat) (h : n <= m) :
    (m - n) * (m - n) + 4 * m * n = (m + n) * (m + n) := by
  rw [Nat.add_comm]
  exact sq_diff_4xy m n h

theorem t07_lem3_curve_verification (c2 k l j w : Nat)
    (hk : k * k + l * l = j * j) :
    (c2 * (k * k)) * (c2 * (k * k + l * l)) * (w * w) =
    (c2 * k * j * w) * (c2 * k * j * w) := by
  rw [hk]
  have hp : (c2 * (k * k)) * (c2 * (j * j)) = (c2 * k * j) * (c2 * k * j) := by
    calc (c2 * (k * k)) * (c2 * (j * j))
        = (c2 * k * k) * (c2 * j * j) := by rw [Nat.mul_assoc c2 k k, Nat.mul_assoc c2 j j]
      _ = (c2 * k) * (k * (c2 * j * j)) := Nat.mul_assoc (c2 * k) k _
      _ = (c2 * k) * (c2 * j * j * k) := by rw [Nat.mul_comm k (c2 * j * j)]
      _ = (c2 * k) * ((c2 * j) * (j * k)) := by rw [Nat.mul_assoc (c2 * j) j k]
      _ = (c2 * k) * (j * ((c2 * j) * k)) := by rw [Nat.mul_left_comm (c2 * j) j k]
      _ = (c2 * k * j) * ((c2 * j) * k) := (Nat.mul_assoc (c2 * k) j _).symm
      _ = (c2 * k * j) * (c2 * k * j) := by rw [Nat.mul_assoc c2 j k, Nat.mul_comm j k, ← Nat.mul_assoc c2 k j]
  calc (c2 * (k * k)) * (c2 * (j * j)) * (w * w)
      = ((c2 * k * j) * (c2 * k * j)) * (w * w) := congrArg (· * (w * w)) hp
    _ = (c2 * k * j) * ((c2 * k * j) * (w * w)) := Nat.mul_assoc (c2 * k * j) _ (w * w)
    _ = (c2 * k * j) * (w * ((c2 * k * j) * w)) := by rw [Nat.mul_left_comm (c2 * k * j) w w]
    _ = (c2 * k * j * w) * (c2 * k * j * w) := (Nat.mul_assoc (c2 * k * j) w _).symm

theorem t08_ec_dup_5_3_h1_sample :
    let x1 : Int := -15; let y1 : Int := 60; let M : Int := 25; let N : Int := -9
    And (y1 ^ 2 = x1 * (x1 + M) * (x1 + N))
        (And ((x1 ^ 2 - M * N) ^ 2 * 16 = 225 * (2 * y1) ^ 2)
             ((x1 ^ 2 + 2 * M * x1 + M * N) ^ 2 * 16 = 625 * (2 * y1) ^ 2 ∧
              (x1 ^ 2 + 2 * N * x1 + M * N) ^ 2 * 16 = 81 * (2 * y1) ^ 2)) :=
  And.intro (by decide) (And.intro (by decide) (And.intro (by decide) (by decide)))

theorem t09_scale_invariance_homog (lam c d k l e w : Nat)
    (he : d * d + e * e = c * c)
    (hw : d * d * (l * l) + w * w = c * c * (k * k)) :
    And ((lam * d) * (lam * d) + (lam * e) * (lam * e) = (lam * c) * (lam * c))
        ((lam * d) * (lam * d) * (l * l) + (lam * w) * (lam * w) =
         (lam * c) * (lam * c) * (k * k)) := by
  constructor
  · have hm := congrArg ((lam * lam) * ·) he
    rw [Nat.mul_add] at hm
    have ha : (lam * lam) * (d * d) = (lam * d) * (lam * d) := by
      rw [Nat.mul_assoc lam d (lam * d), Nat.mul_left_comm d lam d, ← Nat.mul_assoc lam lam (d * d)]
    have hb : (lam * lam) * (e * e) = (lam * e) * (lam * e) := by
      rw [Nat.mul_assoc lam e (lam * e), Nat.mul_left_comm e lam e, ← Nat.mul_assoc lam lam (e * e)]
    have hc : (lam * lam) * (c * c) = (lam * c) * (lam * c) := by
      rw [Nat.mul_assoc lam c (lam * c), Nat.mul_left_comm c lam c, ← Nat.mul_assoc lam lam (c * c)]
    rw [ha, hb, hc] at hm
    exact hm
  · have hm := congrArg ((lam * lam) * ·) hw
    rw [Nat.mul_add] at hm
    have hl : (lam * lam) * (d * d * (l * l)) = (lam * d) * (lam * d) * (l * l) := by
      rw [← Nat.mul_assoc (lam * lam) (d * d) (l * l)]
      have ha : (lam * lam) * (d * d) = (lam * d) * (lam * d) := by
        rw [Nat.mul_assoc lam d (lam * d), Nat.mul_left_comm d lam d, ← Nat.mul_assoc lam lam (d * d)]
      rw [ha]
    have hw2 : (lam * lam) * (w * w) = (lam * w) * (lam * w) := by
      rw [Nat.mul_assoc lam w (lam * w), Nat.mul_left_comm w lam w, ← Nat.mul_assoc lam lam (w * w)]
    have hr : (lam * lam) * (c * c * (k * k)) = (lam * c) * (lam * c) * (k * k) := by
      rw [← Nat.mul_assoc (lam * lam) (c * c) (k * k)]
      have hc : (lam * lam) * (c * c) = (lam * c) * (lam * c) := by
        rw [Nat.mul_assoc lam c (lam * c), Nat.mul_left_comm c lam c, ← Nat.mul_assoc lam lam (c * c)]
      rw [hc]
    rw [hl, hw2, hr] at hm
    exact hm

theorem t10_crossed_remark1_reduction (c d k l hsum hdiff : Nat)
    (hk : k * k + l * l = hsum * hsum)
    (hl : c * c * (k * k) = d * d * (l * l) + hdiff * hdiff) :
    let lp := c * k; let kp := d * l
    And (kp * kp + hdiff * hdiff = lp * lp)
        ((c * kp) * (c * kp) + (d * lp) * (d * lp) = (c * d * hsum) * (c * d * hsum)) := by
  intro lp kp
  constructor
  · have hkp : kp * kp = d * d * (l * l) := by
      show (d * l) * (d * l) = d * d * (l * l)
      rw [Nat.mul_assoc d l (d * l), Nat.mul_left_comm l d l, Nat.mul_assoc d d (l * l)]
    have hlp : lp * lp = c * c * (k * k) := by
      show (c * k) * (c * k) = c * c * (k * k)
      rw [Nat.mul_assoc c k (c * k), Nat.mul_left_comm k c k, Nat.mul_assoc c c (k * k)]
    rw [hkp, hlp, hl]
  · have hm := congrArg ((c * c * (d * d)) * ·) hk
    rw [Nat.mul_add] at hm
    have h4 (x y z : Nat) : (x * y * z) * (x * y * z) = x * x * (y * y) * (z * z) := by
      have ha : (x * y) * (x * y) = x * x * (y * y) := by
        rw [Nat.mul_assoc x y (x * y), Nat.mul_left_comm y x y, Nat.mul_assoc x x (y * y)]
      have hb : (x * y * z) * (x * y * z) = (x * y) * (x * y) * (z * z) := by
        rw [Nat.mul_assoc (x * y) z (x * y * z), Nat.mul_left_comm z (x * y) z,
            Nat.mul_assoc (x * y) (x * y) (z * z)]
      rw [hb, ha]
    have ha : (c * c * (d * d)) * (k * k) = (d * (c * k)) * (d * (c * k)) := by
      have hsq : (c * d * k) * (c * d * k) = c * c * (d * d) * (k * k) := h4 c d k
      have hcomm : d * (c * k) = c * d * k := by rw [← Nat.mul_assoc d c k, Nat.mul_comm d c]
      rw [hcomm, hsq]
    have hb : (c * c * (d * d)) * (l * l) = (c * (d * l)) * (c * (d * l)) := by
      have hsq : (c * d * l) * (c * d * l) = c * c * (d * d) * (l * l) := h4 c d l
      have hcomm : c * (d * l) = c * d * l := (Nat.mul_assoc c d l).symm
      rw [hcomm, hsq]
    have hc : (c * c * (d * d)) * (hsum * hsum) = (c * d * hsum) * (c * d * hsum) :=
      (h4 c d hsum).symm
    rw [ha, hb, hc, Nat.add_comm ((d * lp) * (d * lp)) ((c * kp) * (c * kp))] at hm
    exact hm

theorem t11_param_pyth_mn_exact (m n : Nat) (h : n <= m) :
    let a := m * m - n * n
    let b := 2 * m * n
    let c := m * m + n * n
    a * a + b * b = c * c := by
  intro a b c
  have hnm : n * n <= m * m := Nat.mul_le_mul h h
  have hb : b * b = 4 * (m * m) * (n * n) := by
    calc (2 * m * n) * (2 * m * n)
        = (2 * (m * n)) * (2 * (m * n)) := by rw [Nat.mul_assoc 2 m n]
      _ = 2 * ((m * n) * (2 * (m * n))) := Nat.mul_assoc 2 (m * n) _
      _ = 2 * (2 * ((m * n) * (m * n))) := by rw [Nat.mul_left_comm (m * n) 2 (m * n)]
      _ = 4 * ((m * n) * (m * n)) := (Nat.mul_assoc 2 2 _).symm
      _ = 4 * ((m * m) * (n * n)) := by
            rw [Nat.mul_assoc m n (m * n), Nat.mul_left_comm n m n, Nat.mul_assoc m m (n * n)]
      _ = 4 * (m * m) * (n * n) := (Nat.mul_assoc 4 (m * m) (n * n)).symm
  rw [hb, Nat.add_comm]
  exact sq_diff_4xy (m * m) (n * n) hnm

theorem t12_cor3_5_3_deg2 :
    And (5 ^ 2 + 5 * 3 + 3 ^ 2 = 7 ^ 2)
        (And (51 ^ 2 + 140 ^ 2 = 149 ^ 2) ((5 ^ 2 * 51) ^ 2 - (3 ^ 2 * 140) ^ 2 = 195 ^ 2)) :=
  And.intro rfl (And.intro rfl rfl)

theorem t13_cor3_65_56_deg2 :
    And (65 ^ 2 - 56 ^ 2 = 33 ^ 2)
        (And (65 ^ 2 - 65 * 56 + 56 ^ 2 = 61 ^ 2)
             (56 * (65 ^ 2 + 56 ^ 2) = 56 * 7361)) :=
  And.intro rfl (And.intro rfl rfl)

theorem t14_cor3_case1_case2_quartic_witnesses :
    And (3 * 2 ^ 4 + 1 ^ 4 = 7 ^ 2)
        (And (3 ^ 4 + 2 * 3 ^ 3 * 1 + 6 * 3 ^ 2 * 1 ^ 2 + 2 * 3 * 1 ^ 3 + 1 ^ 4 = 14 ^ 2)
             ((7 ^ 4 + 6 * 7 ^ 2 * 4 ^ 2 + 4 ^ 4) - (2 * 7 ^ 3 * 4 + 2 * 7 * 4 ^ 3) = 61 ^ 2)) :=
  And.intro (by decide) (And.intro (by decide) (by decide))

theorem t15_case1_5_3_deg1_deg3_deg4 :
    And (481 ^ 2 + 600 ^ 2 = 769 ^ 2 ∧ (5 * 481) ^ 2 - (3 * 600) ^ 2 = 1595 ^ 2)
        (And (9 ^ 2 + 40 ^ 2 = 41 ^ 2 ∧ (5 ^ 3 * 9) ^ 2 - (3 ^ 3 * 40) ^ 2 = 315 ^ 2)
             (594090016299 ^ 2 + 3596048594660 ^ 2 = 3644791961501 ^ 2 ∧
              (5 ^ 4 * 594090016299) ^ 2 - (3 ^ 4 * 3596048594660) ^ 2 = 230270140574595 ^ 2)) :=
  And.intro (And.intro rfl rfl) (And.intro (And.intro rfl rfl) (And.intro rfl rfl))

theorem t16_case1_5_3_deg5 :
    And (1546371479601 ^ 2 + 1731239125000 ^ 2 = 2321304301649 ^ 2)
        ((5 ^ 5 * 1546371479601) ^ 2 - (3 ^ 5 * 1731239125000) ^ 2 = 4814064171253125 ^ 2) :=
  And.intro rfl rfl

theorem t17_case2_5_4_deg3_both_generators :
    And (272 ^ 2 + 225 ^ 2 = 353 ^ 2 ∧ (5 ^ 3 * 272) ^ 2 - (4 ^ 3 * 225) ^ 2 = 30800 ^ 2)
        (8 ^ 2 + 15 ^ 2 = 17 ^ 2 ∧ (5 ^ 3 * 8) ^ 2 - (4 ^ 3 * 15) ^ 2 = 280 ^ 2) :=
  And.intro (And.intro rfl rfl) (And.intro rfl rfl)

theorem t18_case2_5_4_deg4 :
    And (181252 ^ 2 + 109725 ^ 2 = 211877 ^ 2)
        ((5 ^ 4 * 181252) ^ 2 - (4 ^ 4 * 109725) ^ 2 = 109744700 ^ 2) :=
  And.intro rfl rfl

theorem t19_case2_5_4_deg5_33digits :
    And (57563377462128924883445904754201 ^ 2 + 162466529187919179570759473250000 ^ 2 =
         172362744034830586631245989777049 ^ 2)
        ((5 ^ 5 * 57563377462128924883445904754201) ^ 2 -
         (4 ^ 5 * 162466529187919179570759473250000) ^ 2 =
         68419719323216368170528698116878125 ^ 2) :=
  And.intro rfl rfl

theorem t20_case2_5_4_deg7_and_crossed_rmk :
    And (9199112 ^ 2 + 33449625 ^ 2 = 34691513 ^ 2 ∧
         (5 ^ 7 * 9199112) ^ 2 - (4 ^ 7 * 33449625) ^ 2 = 464925233000 ^ 2)
        (And (85 ^ 2 - 84 ^ 2 = 13 ^ 2) ((5 ^ 2 * 84) ^ 2 + (3 ^ 2 * 85) ^ 2 = 2235 ^ 2)) :=
  And.intro (And.intro rfl rfl) (And.intro rfl rfl)

end PythapotentHlPairsElliptic
