namespace GroverAmplificationDimReducing

/- Constructive Init-only formalization for arXiv:2612.11332 (Grover amplification in dim-reducing spaces). -/

def maxRyCount (n : Nat) : Nat := n - 1
def maxXCount (n : Nat) : Nat := n
def twiceMaxHadamard (n : Nat) : Nat := n * (n - 1)
def groverAngleCoeff (m : Nat) : Nat := 2 * m + 1
def pythCosNum (q : Nat) : Int := Int.ofNat q * Int.ofNat q - 1
def pythSinNum (q : Nat) : Int := 2 * Int.ofNat q
def pythDen (q : Nat) : Int := Int.ofNat q * Int.ofNat q + 1

theorem ry_lt_n (n : Nat) (hn : 1 ≤ n) : maxRyCount n < maxXCount n := by
  unfold maxRyCount maxXCount
  exact Nat.sub_lt hn (by decide : 0 < 1)

theorem twice_hadamard_eq_n_mul_ry (n : Nat) :
    twiceMaxHadamard n = n * maxRyCount n := rfl

theorem hadamard_zero_when_n_one : twiceMaxHadamard 1 = 0 := by decide

theorem hadamard_monotone (n1 n2 : Nat) (h : n1 ≤ n2) :
    twiceMaxHadamard n1 ≤ twiceMaxHadamard n2 := by
  unfold twiceMaxHadamard
  exact Nat.mul_le_mul h (Nat.sub_le_sub_right h 1)

theorem grover_coeff_zero : groverAngleCoeff 0 = 1 := rfl

theorem grover_coeff_step (m : Nat) :
    groverAngleCoeff (m + 1) = groverAngleCoeff m + 2 := by
  unfold groverAngleCoeff
  rw [Nat.mul_add, Nat.mul_one, Nat.add_right_comm (2 * m) 2 1]

theorem grover_coeff_pos (m : Nat) : 0 < groverAngleCoeff m :=
  Nat.succ_pos (2 * m)

theorem grover_coeff_monotone (m1 m2 : Nat) (h : m1 ≤ m2) :
    groverAngleCoeff m1 ≤ groverAngleCoeff m2 := by
  unfold groverAngleCoeff
  exact Nat.add_le_add_right (Nat.mul_le_mul_left 2 h) 1

theorem amp_bound_monotone (m1 m2 s : Nat) (h : m1 ≤ m2) :
    groverAngleCoeff m1 * s ≤ groverAngleCoeff m2 * s :=
  Nat.mul_le_mul_right s (grover_coeff_monotone m1 m2 h)

theorem amp_bound_step_gap (m s : Nat) :
    groverAngleCoeff (m + 1) * s = groverAngleCoeff m * s + 2 * s := by
  rw [grover_coeff_step, Nat.add_mul]

theorem suffix_range_valid (k n : Nat) (hk : k < n) : 1 ≤ n - k :=
  Nat.sub_pos_of_lt hk

theorem suffix_plus_k_eq_n (k n : Nat) (hk : k ≤ n) : (n - k) + k = n :=
  Nat.sub_add_cancel hk

theorem pyth_identity_num (q : Nat) :
    pythCosNum q * pythCosNum q + pythSinNum q * pythSinNum q = pythDen q * pythDen q := by
  unfold pythCosNum pythSinNum pythDen
  have hquad : ∀ Q : Int, (Q - 1) * (Q - 1) + 4 * Q = (Q + 1) * (Q + 1) := by
    intro Q
    have hone : (1 : Int) * 1 = 1 := rfl
    have h1 : (Q - 1) * (Q - 1) = Q * Q - 2 * Q + 1 := by
      rw [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.add_mul]
      rw [Int.neg_mul, Int.mul_neg, Int.neg_mul_neg, Int.one_mul, Int.mul_one, hone]
      rw [Int.add_assoc (Q * Q) (-Q), ← Int.add_assoc (-Q) (-Q) 1]
      rw [← Int.neg_add (a := Q) (b := Q), ← Int.two_mul Q, ← Int.add_assoc, ← Int.sub_eq_add_neg]
    have h3 : (Q + 1) * (Q + 1) = Q * Q + 2 * Q + 1 := by
      rw [Int.mul_add, Int.add_mul, Int.add_mul, Int.one_mul, Int.mul_one, hone]
      rw [Int.add_assoc (Q * Q) Q, ← Int.add_assoc Q Q 1, ← Int.two_mul Q, ← Int.add_assoc]
    rw [h1, h3, Int.sub_eq_add_neg]
    have hy : -(2 * Q) + 4 * Q = 2 * Q := by
      have h4 : (4 : Int) = 2 + 2 := rfl
      rw [h4, Int.add_mul, ← Int.add_assoc, Int.add_left_neg, Int.zero_add]
    calc
      Q * Q + -(2 * Q) + 1 + 4 * Q
        = Q * Q + -(2 * Q) + (1 + 4 * Q) := Int.add_assoc _ _ _
      _ = Q * Q + -(2 * Q) + (4 * Q + 1) := by rw [Int.add_comm 1 (4 * Q)]
      _ = Q * Q + (-(2 * Q) + 4 * Q + 1) := by rw [Int.add_assoc (Q * Q), Int.add_assoc (-(2 * Q))]
      _ = Q * Q + (2 * Q + 1) := by rw [hy]
      _ = Q * Q + 2 * Q + 1 := (Int.add_assoc _ _ _).symm
  have h2 : (2 * Int.ofNat q) * (2 * Int.ofNat q) = 4 * (Int.ofNat q * Int.ofNat q) := by
    have c1 : (2 * Int.ofNat q) * (2 * Int.ofNat q) = 2 * (Int.ofNat q * (2 * Int.ofNat q)) := Int.mul_assoc _ _ _
    rw [c1, Int.mul_left_comm (Int.ofNat q) 2 (Int.ofNat q), ← Int.mul_assoc 2 2]
    rfl
  rw [h2]
  exact hquad (Int.ofNat q * Int.ofNat q)

theorem rot_norm_sq_invariant (c s x y : Int) (hcs : c * c + s * s = 1) :
    (c * x - s * y) * (c * x - s * y) + (s * x + c * y) * (s * x + c * y) = x * x + y * y := by
  have ea : (c * x - s * y) * (c * x - s * y) =
      (c * x) * (c * x) - 2 * ((c * x) * (s * y)) + (s * y) * (s * y) := by
    rw [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.add_mul]
    rw [Int.neg_mul_neg, Int.neg_mul, Int.mul_neg, Int.mul_comm (s * y) (c * x)]
    rw [Int.add_assoc ((c * x) * (c * x)) (-((c * x) * (s * y)))]
    rw [← Int.add_assoc (-((c * x) * (s * y))) (-((c * x) * (s * y))) ((s * y) * (s * y))]
    rw [← Int.neg_add, ← Int.two_mul, ← Int.add_assoc, ← Int.sub_eq_add_neg]
  have eb : (s * x + c * y) * (s * x + c * y) =
      (s * x) * (s * x) + 2 * ((s * x) * (c * y)) + (c * y) * (c * y) := by
    rw [Int.mul_add, Int.add_mul, Int.add_mul, Int.mul_comm (c * y) (s * x)]
    rw [Int.add_assoc ((s * x) * (s * x)) ((s * x) * (c * y))]
    rw [← Int.add_assoc ((s * x) * (c * y)) ((s * x) * (c * y)) ((c * y) * (c * y))]
    rw [← Int.two_mul, ← Int.add_assoc]
  have cross_eq : (c * x) * (s * y) = (s * x) * (c * y) := by
    calc
      (c * x) * (s * y) = c * (x * (s * y)) := Int.mul_assoc c x (s * y)
      _ = c * (s * (x * y)) := by rw [Int.mul_left_comm x s y]
      _ = s * (c * (x * y)) := Int.mul_left_comm c s (x * y)
      _ = s * (x * (c * y)) := by rw [Int.mul_left_comm c x y]
      _ = (s * x) * (c * y) := (Int.mul_assoc s x (c * y)).symm
  have cx_sq : (c * x) * (c * x) = (c * c) * (x * x) := by
    calc
      (c * x) * (c * x) = c * (x * (c * x)) := Int.mul_assoc c x (c * x)
      _ = c * (c * (x * x)) := by rw [Int.mul_left_comm x c x]
      _ = (c * c) * (x * x) := (Int.mul_assoc c c (x * x)).symm
  have sy_sq : (s * y) * (s * y) = (s * s) * (y * y) := by
    calc
      (s * y) * (s * y) = s * (y * (s * y)) := Int.mul_assoc s y (s * y)
      _ = s * (s * (y * y)) := by rw [Int.mul_left_comm y s y]
      _ = (s * s) * (y * y) := (Int.mul_assoc s s (y * y)).symm
  have sx_sq : (s * x) * (s * x) = (s * s) * (x * x) := by
    calc
      (s * x) * (s * x) = s * (x * (s * x)) := Int.mul_assoc s x (s * x)
      _ = s * (s * (x * x)) := by rw [Int.mul_left_comm x s x]
      _ = (s * s) * (x * x) := (Int.mul_assoc s s (x * x)).symm
  have cy_sq : (c * y) * (c * y) = (c * c) * (y * y) := by
    calc
      (c * y) * (c * y) = c * (y * (c * y)) := Int.mul_assoc c y (c * y)
      _ = c * (c * (y * y)) := by rw [Int.mul_left_comm y c y]
      _ = (c * c) * (y * y) := (Int.mul_assoc c c (y * y)).symm
  rw [ea, eb, cross_eq, cx_sq, sy_sq, sx_sq, cy_sq, Int.sub_eq_add_neg]
  have cancel : ∀ T A B C D : Int, (A + -T + B) + (C + T + D) = (A + C) + (B + D) := by
    intro T A B C D
    calc
      (A + -T + B) + (C + T + D)
        = (A + (-T + B)) + (C + (T + D)) := by rw [Int.add_assoc A, Int.add_assoc C]
      _ = A + ((-T + B) + (C + (T + D))) := Int.add_assoc A _ _
      _ = A + ((B + -T) + ((T + D) + C)) := by rw [Int.add_comm (-T) B, Int.add_comm C (T + D)]
      _ = A + (B + (-T + ((T + D) + C))) := by rw [Int.add_assoc B (-T)]
      _ = A + (B + ((-T + (T + D)) + C)) := by rw [Int.add_assoc (-T) (T + D) C]
      _ = A + (B + (((-T + T) + D) + C)) := by rw [← Int.add_assoc (-T) T D]
      _ = A + (B + ((0 + D) + C)) := by rw [Int.add_left_neg T]
      _ = A + (B + (D + C)) := by rw [Int.zero_add D]
      _ = A + ((B + D) + C) := by rw [Int.add_assoc B D C]
      _ = A + (C + (B + D)) := by rw [Int.add_comm (B + D) C]
      _ = (A + C) + (B + D) := (Int.add_assoc A C (B + D)).symm
  rw [cancel (2 * (s * x * (c * y))) ((c * c) * (x * x)) ((s * s) * (y * y)) ((s * s) * (x * x)) ((c * c) * (y * y))]
  rw [← Int.add_mul (c * c) (s * s) (x * x), ← Int.add_mul (s * s) (c * c) (y * y)]
  rw [Int.add_comm (s * s) (c * c), hcs, Int.one_mul, Int.one_mul]

theorem interval_midpoint_ge_left (l u : Int) (h : l ≤ u) :
    2 * l ≤ l + u := by
  have h1 : l + l ≤ l + u := Int.add_le_add_left h l
  rw [← Int.two_mul l] at h1
  exact h1

theorem interval_midpoint_le_right (l u : Int) (h : l ≤ u) :
    l + u ≤ 2 * u := by
  have h1 : l + u ≤ u + u := Int.add_le_add_right h u
  rw [← Int.two_mul u] at h1
  exact h1

theorem interval_nonempty_of_phase_le (l u : Nat) (h : l ≤ u) : l + (u - l) = u :=
  Nat.add_sub_cancel' h

theorem dim_reduction_strict (m n : Nat) (hm : m < n) : m ≤ n - 1 :=
  Nat.le_sub_one_of_lt hm

theorem reflection_sign_involutive (a : Int) : -(-a) = a := Int.neg_neg a

theorem phase_width_monotone (chi s1 s2 : Nat) (hs : s1 ≤ s2) :
    chi + 2 * s1 ≤ chi + 2 * s2 :=
  Nat.add_le_add_left (Nat.mul_le_mul_left 2 hs) chi

end GroverAmplificationDimReducing
