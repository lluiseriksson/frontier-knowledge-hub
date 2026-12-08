namespace IdentitySandpileCentralSquare

/-- Discrete 2D Laplacian at grid site with center `c` and 4 orthogonal neighbors `n e s w`. -/
def discLap (c n e s w : Int) : Int := (n + e + s + w) - 4 * c

/-- Toppling conserved sand count after firing `k` times at center losing `4*k`. -/
def toppleCenter (c k : Int) : Int := c - 4 * k

/-- Neighbor sand count after center fires `k` times. -/
def toppleNeighbor (nb k : Int) : Int := nb + k

theorem toppling_total_conserved (c n e s w k : Int) :
    toppleCenter c k + toppleNeighbor n k + toppleNeighbor e k + toppleNeighbor s k + toppleNeighbor w k =
      c + n + e + s + w := by
  dsimp [toppleCenter, toppleNeighbor]
  rw [Int.sub_eq_add_neg (a := c) (b := 4 * k)]
  -- Group +k terms: (n+k) + (e+k) + (s+k) + (w+k) sums to (n+e+s+w) + 4*k
  have h2 : (n + k) + (e + k) = (n + e) + 2 * k := by
    rw [← Int.add_assoc (n + k) e k, Int.add_assoc n k e, Int.add_comm k e, ← Int.add_assoc n e k]
    rw [Int.add_assoc (n + e) k k, Int.two_mul k]
  have h3 : ((n + e) + 2 * k) + (s + k) = (n + e + s) + 3 * k := by
    rw [← Int.add_assoc (n + e + 2 * k) s k, Int.add_assoc (n + e) (2 * k) s]
    rw [Int.add_comm (2 * k) s, ← Int.add_assoc (n + e) s (2 * k)]
    rw [Int.add_assoc (n + e + s) (2 * k) k]
    have h21 : 2 * k + k = 3 * k := by
      have hm : 2 * k + 1 * k = (2 + 1) * k := (Int.add_mul 2 1 k).symm
      rw [Int.one_mul] at hm
      exact hm
    rw [h21]
  have h4 : ((n + e + s) + 3 * k) + (w + k) = (n + e + s + w) + 4 * k := by
    rw [← Int.add_assoc (n + e + s + 3 * k) w k, Int.add_assoc (n + e + s) (3 * k) w]
    rw [Int.add_comm (3 * k) w, ← Int.add_assoc (n + e + s) w (3 * k)]
    rw [Int.add_assoc (n + e + s + w) (3 * k) k]
    have h31 : 3 * k + k = 4 * k := by
      have hm : 3 * k + 1 * k = (3 + 1) * k := (Int.add_mul 3 1 k).symm
      rw [Int.one_mul] at hm
      exact hm
    rw [h31]
  rw [Int.add_assoc (c + -(4 * k)) (n + k) (e + k), h2]
  rw [Int.add_assoc (c + -(4 * k)) ((n + e) + 2 * k) (s + k), h3]
  rw [Int.add_assoc (c + -(4 * k)) ((n + e + s) + 3 * k) (w + k), h4]
  rw [Int.add_assoc c (-(4 * k)) ((n + e + s + w) + 4 * k)]
  rw [Int.add_comm (n + e + s + w) (4 * k), ← Int.add_assoc (-(4 * k)) (4 * k) (n + e + s + w)]
  rw [Int.add_left_neg, Int.zero_add]
  rw [← Int.add_assoc c (n + e + s) w, ← Int.add_assoc c (n + e) s, ← Int.add_assoc c n e]

theorem laplacian_parabolic_potential (i j : Int) :
    discLap (i * i + j * j)
      ((i + 1) * (i + 1) + j * j) (i * i + (j + 1) * (j + 1))
      ((i - 1) * (i - 1) + j * j) (i * i + (j - 1) * (j - 1)) = 4 := by
  dsimp [discLap]
  have swap2 : forall u v w z : Int, (u + v) + (w + z) = (u + w) + (v + z) := by
    intro u v w z
    rw [Int.add_assoc u v (w + z), ← Int.add_assoc v w z, Int.add_comm v w]
    rw [Int.add_assoc w v z, ← Int.add_assoc u w (v + z)]
  have h1d : forall x : Int, (x + 1) * (x + 1) + (x - 1) * (x - 1) = 2 * (x * x) + 2 := by
    intro x
    rw [Int.add_mul x 1 (x + 1), Int.mul_add x x 1, Int.one_mul, Int.mul_one]
    rw [Int.sub_mul x 1 (x - 1), Int.mul_sub x x 1, Int.one_mul, Int.mul_one]
    have hm : (x * x + x) + (x + 1) = x * x + 2 * x + 1 := by
      rw [← Int.add_assoc (x * x + x) x 1, Int.add_assoc (x * x) x x, ← Int.two_mul x]
    have hn : (x * x - x) - (x - 1) = x * x - 2 * x + 1 := by
      rw [Int.sub_eq_add_neg (a := x * x - x) (b := x - 1), Int.sub_eq_add_neg (a := x) (b := 1)]
      rw [Int.neg_add (a := x) (b := -1), Int.neg_neg]
      rw [Int.sub_eq_add_neg (a := x * x) (b := x)]
      rw [← Int.add_assoc (x * x + -x) (-x) 1, Int.add_assoc (x * x) (-x) (-x)]
      have h2x : -x + -x = -(2 * x) := by
        rw [← Int.neg_add (a := x) (b := x), ← Int.two_mul x]
      rw [h2x, ← Int.sub_eq_add_neg (a := x * x) (b := 2 * x)]
    rw [hm, hn, Int.sub_eq_add_neg (a := x * x) (b := 2 * x)]
    rw [Int.add_assoc (x * x + 2 * x) 1 (x * x + -(2 * x) + 1)]
    rw [Int.add_comm 1 (x * x + -(2 * x) + 1)]
    rw [Int.add_assoc (x * x + -(2 * x)) 1 1]
    have h11 : (1 : Int) + 1 = 2 := by decide
    rw [h11, ← Int.add_assoc (x * x + 2 * x) (x * x + -(2 * x)) 2]
    rw [swap2 (x * x) (2 * x) (x * x) (-(2 * x))]
    rw [Int.add_right_neg, Int.add_zero, ← Int.two_mul (x * x)]
  have hsum : ((i + 1) * (i + 1) + j * j) + (i * i + (j + 1) * (j + 1)) +
      ((i - 1) * (i - 1) + j * j) + (i * i + (j - 1) * (j - 1)) =
      4 * (i * i + j * j) + 4 := by
    rw [Int.add_assoc (((i + 1) * (i + 1) + j * j) + (i * i + (j + 1) * (j + 1)))]
    rw [swap2 ((i + 1) * (i + 1) + j * j) (i * i + (j + 1) * (j + 1)) ((i - 1) * (i - 1) + j * j) (i * i + (j - 1) * (j - 1))]
    rw [swap2 ((i + 1) * (i + 1)) (j * j) ((i - 1) * (i - 1)) (j * j)]
    rw [swap2 (i * i) ((j + 1) * (j + 1)) (i * i) ((j - 1) * (j - 1))]
    rw [h1d i, ← Int.two_mul (j * j), ← Int.two_mul (i * i), h1d j]
    rw [Int.add_assoc (2 * (i * i)) 2 (2 * (j * j)), Int.add_comm 2 (2 * (j * j))]
    rw [← Int.add_assoc (2 * (i * i)) (2 * (j * j)) 2, ← Int.mul_add 2 (i * i) (j * j)]
    rw [swap2 (2 * (i * i + j * j)) 2 (2 * (i * i + j * j)) 2]
    have h22 : (2 : Int) + 2 = 4 := by decide
    have h4x : 2 * (i * i + j * j) + 2 * (i * i + j * j) = 4 * (i * i + j * j) := by
      rw [← Int.add_mul 2 2 (i * i + j * j)]
      rfl
    rw [h22, h4x]
  rw [hsum, Int.add_comm (4 * (i * i + j * j)) 4, Int.add_sub_cancel]

theorem laplacian_harmonic_linear (a b i j : Int) :
    discLap (a * i + b * j)
      (a * (i + 1) + b * j) (a * i + b * (j + 1))
      (a * (i - 1) + b * j) (a * i + b * (j - 1)) = 0 := by
  dsimp [discLap]
  have swap2 : forall u v w z : Int, (u + v) + (w + z) = (u + w) + (v + z) := by
    intro u v w z
    rw [Int.add_assoc u v (w + z), ← Int.add_assoc v w z, Int.add_comm v w]
    rw [Int.add_assoc w v z, ← Int.add_assoc u w (v + z)]
  have hl1 : forall c x : Int, c * (x + 1) + c * (x - 1) = 2 * (c * x) := by
    intro c x
    rw [← Int.mul_add c (x + 1) (x - 1)]
    have hx : (x + 1) + (x - 1) = 2 * x := by
      rw [Int.sub_eq_add_neg (a := x) (b := 1), Int.add_assoc x 1 (x + -1)]
      rw [Int.add_comm 1 (x + -1), Int.add_assoc x (-1) 1, Int.add_left_neg, Int.add_zero, ← Int.two_mul x]
    rw [hx, ← Int.mul_assoc c 2 x, Int.mul_comm c 2, Int.mul_assoc 2 c x]
  have hall : (a * (i + 1) + b * j) + (a * i + b * (j + 1)) +
      (a * (i - 1) + b * j) + (a * i + b * (j - 1)) = 4 * (a * i + b * j) := by
    rw [Int.add_assoc ((a * (i + 1) + b * j) + (a * i + b * (j + 1)))]
    rw [swap2 (a * (i + 1) + b * j) (a * i + b * (j + 1)) (a * (i - 1) + b * j) (a * i + b * (j - 1))]
    rw [swap2 (a * (i + 1)) (b * j) (a * (i - 1)) (b * j)]
    rw [swap2 (a * i) (b * (j + 1)) (a * i) (b * (j - 1))]
    rw [hl1 a i, ← Int.two_mul (b * j), ← Int.two_mul (a * i), hl1 b j]
    rw [← Int.mul_add 2 (a * i) (b * j)]
    rw [← Int.add_mul 2 2 (a * i + b * j)]
    rfl
  rw [hall, Int.sub_self]

theorem comparison_step_slack {lapF lapG : Int} (hf : lapF <= 3) (hg : 3 <= lapG) :
    lapF <= lapG := Int.le_trans hf hg

theorem comparison_zero_max_iff {f g : Int} (h : f <= g) : 0 <= g - f :=
  Int.sub_nonneg.mpr h

theorem odometer_quad_lower_monotone {C m1 m2 : Int} (hC : 0 <= C) (hm1 : 0 <= m1) (hm : m1 <= m2) :
    C * (m1 * m1) <= C * (m2 * m2) := by
  have hm2 : m1 * m1 <= m2 * m2 := by
    have h1 : m1 * m1 <= m1 * m2 := Int.mul_le_mul_of_nonneg_left hm hm1
    have h2 : m1 * m2 <= m2 * m2 := Int.mul_le_mul_of_nonneg_right hm (Int.le_trans hm1 hm)
    exact Int.le_trans h1 h2
  exact Int.mul_le_mul_of_nonneg_left hm2 hC

theorem odometer_nonpositive_neg {C m u : Int} (hC : 0 <= C) (hu1 : -(C * (m * m)) <= u) (hu2 : u <= 0) :
    u <= C * (m * m) := by
  have hcm : 0 <= C * (m * m) := by
    cases Int.le_total 0 m with
    | inl hp => exact Int.mul_nonneg hC (Int.mul_nonneg hp hp)
    | inr hn =>
      have h0 : 0 <= -m := Int.neg_nonneg.mpr hn
      have hsq : 0 <= m * m := by
        rw [← Int.neg_mul_neg]
        exact Int.mul_nonneg h0 h0
      exact Int.mul_nonneg hC hsq
  have _ := hu1
  exact Int.le_trans hu2 hcm

theorem boundary_estimate_pos {m j : Int} (h : j < m) : 0 < m - j :=
  Int.sub_pos.mpr h

theorem boundary_estimate_neg_odo {u m j : Int} (h : m - j <= -u) : u <= -(m - j) := by
  have hneg := Int.neg_le_neg h
  rw [Int.neg_neg] at hneg
  exact hneg

theorem angular_mono_row_step {h0 h1 h2 : Int} (hs : h1 <= h2) (ht : h0 <= h1) : h0 <= h2 :=
  Int.le_trans ht hs

theorem transverse_mono_corner_chain {hdiag hmid h0 : Int} (h1 : hdiag <= hmid) (h2 : hmid <= h0) :
    hdiag <= h0 := Int.le_trans h1 h2

theorem diagonal_concavity_diff_order {bPrev bCur bNext : Int} (h : bPrev + bNext <= 2 * bCur) :
    bNext - bCur <= bCur - bPrev := by
  rw [Int.two_mul] at h
  have h1 := Int.add_le_add_right h (-bCur)
  rw [Int.add_assoc bCur bCur (-bCur), Int.add_right_neg, Int.add_zero] at h1
  rw [Int.add_comm bPrev bNext, Int.add_assoc bNext bPrev (-bCur), Int.add_comm bPrev (-bCur)] at h1
  rw [← Int.add_assoc bNext (-bCur) bPrev, ← Int.sub_eq_add_neg (a := bNext) (b := bCur)] at h1
  have h2 := Int.add_le_add_right h1 (-bPrev)
  rw [Int.add_assoc (bNext - bCur) bPrev (-bPrev), Int.add_right_neg, Int.add_zero] at h2
  rw [← Int.sub_eq_add_neg (a := bCur) (b := bPrev)] at h2
  exact h2

theorem diagonal_concavity_step_nonincreasing {b0 b1 b2 : Int} (hc : b0 + b2 <= 2 * b1) (hd : b1 <= b0) :
    b2 <= b1 := by
  have hdiff : b2 - b1 <= b1 - b0 := diagonal_concavity_diff_order hc
  have h0 : b1 - b0 <= 0 := by
    have ha := Int.add_le_add_right hd (-b0)
    rw [Int.add_right_neg, ← Int.sub_eq_add_neg (a := b1) (b := b0)] at ha
    exact ha
  have hle : b2 - b1 <= 0 := Int.le_trans hdiff h0
  have hb := Int.add_le_add_right hle b1
  rw [Int.sub_add_cancel, Int.zero_add] at hb
  exact hb

theorem stable_bound_lt_four {s : Int} (hs : s <= 3) : s < 4 :=
  Int.lt_of_le_of_lt hs (by decide : (3 : Int) < 4)

theorem central_box_size_odd (m : Nat) (hm : 1 <= m) : 2 * m - 1 + 1 = 2 * m :=
  Nat.sub_add_cancel (by
    have h : 2 * 1 <= 2 * m := Nat.mul_le_mul_left 2 hm
    exact Nat.le_trans (by decide : 1 <= 2 * 1) h)

theorem identity_double_constant_height : 2 + 2 - 4 * 0 = (4 : Int) := by
  decide

theorem dihedral_eightfold_square (i j : Int) : (i * i + j * j) = (j * j + i * i) :=
  Int.add_comm (i * i) (j * j)

theorem reflection_sign_invariance (i : Int) : (-i) * (-i) = i * i :=
  Int.neg_mul_neg i i

theorem wired_boundary_margin_positive (m : Nat) : 0 < 2 * m + 1 :=
  Nat.succ_pos (2 * m)

theorem recurrent_excess_conservation {total firing : Int} (hf : 0 <= firing) :
    total <= total + firing := by
  have h := Int.add_le_add_left hf total
  rw [Int.add_zero] at h
  exact h

end IdentitySandpileCentralSquare
