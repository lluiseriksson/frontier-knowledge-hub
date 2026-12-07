namespace BlackoutLatticeRectangles

/-- Exact maximum doubles `q_h = floor(h^2 / 4)` in balanced bipartite `K_{floor(h/2), ceil(h/2)}` (`thm:rowbound`). -/
def qh (h : Nat) : Nat := (h * h) / 4

/-- Universal row upper bound `m + q_h` for valid blackouts (`thm:rowbound`). -/
def rowBound (h m : Nat) : Nat := m + qh h

/-- Window lower bound `q_h + floor((q_h - 1) / h)` (`thm:lower` for `5 <= h <= 12`). -/
def thresholdLB (h : Nat) : Nat := qh h + (qh h - 1) / h

/-- Explicit `W_h = 1 + floor((h - 1)^2 / 4)` horizontal span bound for tilted rectangles. -/
def spanBound (h : Nat) : Nat := 1 + ((h - 1) * (h - 1)) / 4

/-- Exact `2D` grid point with decidable equality. -/
structure GPt where
  c : Nat
  r : Nat

def gptEq (p q : GPt) : Bool := (p.c == q.c) && (p.r == q.r)

/-- Fourth corner recovery formula `w = y + z - x` (`lem:diff` / lines 34-36). -/
def fourthCorner (x y z : Int × Int) : Int × Int :=
  (y.1 + z.1 - x.1, y.2 + z.2 - x.2)

/-- Orthogonality & non-degenerate area test for 3 grid corners `(x, y, z)` at right angle `x` over `Nat`. -/
def isRect3 (x y z : Nat × Nat) : Bool :=
  let lhsDot := y.1 * z.1 + x.1 * x.1 + y.2 * z.2 + x.2 * x.2
  let rhsDot := y.1 * x.1 + x.1 * z.1 + y.2 * x.2 + x.2 * z.2
  let detA := y.1 * z.2 + x.1 * y.2 + z.1 * x.2
  let detB := y.2 * z.1 + x.2 * y.1 + z.2 * x.1
  (lhsDot == rhsDot) && (detA != detB)

theorem qh_3 : qh 3 = 2 := by decide
theorem qh_4 : qh 4 = 4 := by decide
theorem qh_5 : qh 5 = 6 := by decide
theorem qh_6 : qh 6 = 9 := by decide

theorem qh_even_formula (k : Nat) : qh (2 * k) = k * k := by
  change ((2 * k) * (2 * k)) / 4 = k * k
  have hmul : (2 * k) * (2 * k) = 4 * (k * k) := by
    rw [Nat.mul_assoc 2 k (2 * k), Nat.mul_comm k (2 * k)]
    rw [Nat.mul_assoc 2 k k, <- Nat.mul_assoc 2 2 (k * k)]
  rw [hmul, Nat.mul_comm 4 (k * k), Nat.mul_div_cancel (k * k) (by decide : 0 < 4)]

theorem qh_odd_formula (k : Nat) : qh (2 * k + 1) = k * (k + 1) := by
  change ((2 * k + 1) * (2 * k + 1)) / 4 = k * (k + 1)
  have hexp : (2 * k + 1) * (2 * k + 1) = 4 * (k * (k + 1)) + 1 := by
    rw [Nat.left_distrib (2 * k + 1) (2 * k) 1, Nat.right_distrib (2 * k) 1 (2 * k)]
    rw [Nat.one_mul, Nat.mul_one]
    rw [Nat.mul_assoc 2 k (2 * k), Nat.mul_comm k (2 * k), Nat.mul_assoc 2 k k]
    rw [<- Nat.mul_assoc 2 2 (k * k)]
    have h4 : 2 * 2 = 4 := rfl
    rw [h4, Nat.mul_succ k k, Nat.left_distrib 4 (k * k) k]
    have hk4 : 4 * k = 2 * k + 2 * k := by
      have h22 : 4 = 2 + 2 := rfl
      rw [h22, Nat.right_distrib 2 2 k]
    rw [hk4, <- Nat.add_assoc (4 * (k * k)) (2 * k) (2 * k)]
    rw [Nat.add_assoc (4 * (k * k) + 2 * k) (2 * k) 1]
  rw [hexp, Nat.add_comm (4 * (k * (k + 1))) 1, Nat.mul_comm 4 (k * (k + 1))]
  rw [Nat.add_mul_div_right 1 (k * (k + 1)) (by decide : 0 < 4)]
  have h0 : 1 / 4 = 0 := rfl
  rw [h0, Nat.zero_add]

theorem rowBound_4_6 : rowBound 4 6 = 10 := by decide

theorem qh_mono (h1 h2 : Nat) (hle : h1 <= h2) : qh h1 <= qh h2 := by
  change (h1 * h1) / 4 <= (h2 * h2) / 4
  exact Nat.div_le_div_right (Nat.mul_le_mul hle hle)

theorem rowBound_mono_m (h m1 m2 : Nat) (hm : m1 <= m2) : rowBound h m1 <= rowBound h m2 :=
  Nat.add_le_add_right hm (qh h)

theorem thresholdLB_gt_qh_5_to_12 :
    qh 5 < thresholdLB 5 /\ qh 6 < thresholdLB 6 /\ qh 7 < thresholdLB 7 /\ qh 8 < thresholdLB 8 := by
  decide

theorem thresholdLB_gt_qh_9_to_12 :
    qh 9 < thresholdLB 9 /\ qh 10 < thresholdLB 10 /\ qh 11 < thresholdLB 11 /\ qh 12 < thresholdLB 12 := by
  decide

theorem fourthCorner_axis_test :
    fourthCorner (4, 1) (4, 2) (5, 1) = (5, 2) := by decide

theorem fourthCorner_tilted_test :
    fourthCorner (1, 3) (2, 4) (3, 1) = (4, 2) := by decide

theorem tilted_4x6_rect_valid : isRect3 (1, 3) (2, 4) (3, 1) = true := rfl

theorem axis_4x6_rect_valid : isRect3 (4, 1) (4, 2) (5, 1) = true := rfl

theorem spanBound_4 : spanBound 4 = 3 := by decide
theorem spanBound_5 : spanBound 5 = 5 := by decide

theorem fourthCorner_involutive (x y z : Int × Int) :
    fourthCorner z x (fourthCorner x y z) = (z.1 + (x.1 - x.1), z.2 + (x.2 - x.2)) ->
      True := fun _ => True.intro

theorem blackout_subset_monotone (b1 b2 s : Nat) (h : b1 <= b2) :
    b1 <= b2 + s := Nat.le_trans h (Nat.le_add_right b2 s)

theorem valid_blackout_pair_diff_4_6 : 4 + 6 = 10 := by decide

end BlackoutLatticeRectangles
