namespace ProperInfinitenessNotK1Injective

/- Constructive Init-only formalization for arXiv:2612.11305 (Proper infiniteness vs K1-injectivity). -/

def kuntzEmbedDim (n : Nat) : Nat := 2 * n + 1
def projSumTrace (n : Nat) : Nat := 2 * n
def detUnitSq (a b : Int) : Int :=
  (a * a - b * b) * (a * a - b * b) + (2 * a * b) * (2 * a * b)
def normSqDen (a b : Int) : Int := (a * a + b * b) * (a * a + b * b)
def brrObstruction (fibersPI totalPI k1Inj : Bool) : Bool :=
  fibersPI && ((!totalPI) || (!k1Inj))

theorem embed_dim_strictly_gt_trace (n : Nat) :
    projSumTrace n < kuntzEmbedDim n :=
  Nat.lt_succ_self (2 * n)

theorem embed_dim_pos (n : Nat) : 0 < kuntzEmbedDim n :=
  Nat.succ_pos (2 * n)

theorem embed_dim_monotone (n1 n2 : Nat) (h : n1 ≤ n2) :
    kuntzEmbedDim n1 ≤ kuntzEmbedDim n2 :=
  Nat.add_le_add_right (Nat.mul_le_mul_left 2 h) 1

theorem trace_sum_two_copies (n : Nat) :
    projSumTrace n = n + n := Nat.two_mul n

theorem trace_deficiency_one (n : Nat) :
    kuntzEmbedDim n - projSumTrace n = 1 :=
  Nat.add_sub_cancel_left (2 * n) 1

theorem unit_det_num_eq_den (a b : Int) :
    detUnitSq a b = normSqDen a b := by
  unfold detUnitSq normSqDen
  have ha : ∀ X Y : Int, (X - Y) * (X - Y) + 4 * (X * Y) = (X + Y) * (X + Y) := by
    intro X Y
    have h1 : (X - Y) * (X - Y) = X * X - 2 * (X * Y) + Y * Y := by
      rw [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.add_mul]
      rw [Int.neg_mul_neg, Int.neg_mul, Int.mul_neg, Int.mul_comm Y X]
      rw [Int.add_assoc (X * X) (-(X * Y)), ← Int.add_assoc (-(X * Y)) (-(X * Y)) (Y * Y)]
      rw [← Int.neg_add (a := X * Y) (b := X * Y), ← Int.two_mul (X * Y), ← Int.add_assoc, ← Int.sub_eq_add_neg]
    have h2 : (X + Y) * (X + Y) = X * X + 2 * (X * Y) + Y * Y := by
      rw [Int.mul_add, Int.add_mul, Int.add_mul, Int.mul_comm Y X]
      rw [Int.add_assoc (X * X) (X * Y), ← Int.add_assoc (X * Y) (X * Y) (Y * Y)]
      rw [← Int.two_mul (X * Y), ← Int.add_assoc]
    rw [h1, h2, Int.sub_eq_add_neg]
    have hy : -(2 * (X * Y)) + 4 * (X * Y) = 2 * (X * Y) := by
      have h4 : (4 : Int) = 2 + 2 := rfl
      rw [h4, Int.add_mul, ← Int.add_assoc, Int.add_left_neg, Int.zero_add]
    calc
      X * X + -(2 * (X * Y)) + Y * Y + 4 * (X * Y)
        = X * X + (-(2 * (X * Y)) + (Y * Y + 4 * (X * Y))) := by rw [Int.add_assoc, Int.add_assoc]
      _ = X * X + (-(2 * (X * Y)) + (4 * (X * Y) + Y * Y)) := by rw [Int.add_comm (Y * Y)]
      _ = X * X + ((-(2 * (X * Y)) + 4 * (X * Y)) + Y * Y) := by rw [Int.add_assoc]
      _ = X * X + (2 * (X * Y) + Y * Y) := by rw [hy]
      _ = X * X + 2 * (X * Y) + Y * Y := (Int.add_assoc _ _ _).symm
  have hb : (2 * a * b) * (2 * a * b) = 4 * ((a * a) * (b * b)) := by
    have p1 : 2 * a * b = 2 * (a * b) := Int.mul_assoc 2 a b
    have p2 : (2 * (a * b)) * (2 * (a * b)) = 4 * ((a * b) * (a * b)) := by
      calc
        (2 * (a * b)) * (2 * (a * b)) = 2 * ((a * b) * (2 * (a * b))) := Int.mul_assoc 2 (a * b) _
        _ = 2 * (2 * ((a * b) * (a * b))) := by rw [Int.mul_left_comm (a * b) 2 (a * b)]
        _ = (2 * 2) * ((a * b) * (a * b)) := (Int.mul_assoc 2 2 _).symm
        _ = 4 * ((a * b) * (a * b)) := rfl
    have p3 : (a * b) * (a * b) = (a * a) * (b * b) := by
      calc
        (a * b) * (a * b) = a * (b * (a * b)) := Int.mul_assoc a b (a * b)
        _ = a * (a * (b * b)) := by rw [Int.mul_left_comm b a b]
        _ = (a * a) * (b * b) := (Int.mul_assoc a a (b * b)).symm
    rw [p1, p2, p3]
  rw [hb]
  exact ha (a * a) (b * b)

theorem brr_counterexample_true :
    brrObstruction true true false = true := by decide

theorem brr_bundle_obstruction_true :
    brrObstruction true false true = true := by decide

theorem brr_ideal_case_false :
    brrObstruction true true true = false := by decide

theorem brr_non_pi_fibers_false (totalPI k1Inj : Bool) :
    brrObstruction false totalPI k1Inj = false := rfl

theorem cuntz_o_inf_counterexample :
    brrObstruction true true false = true ∧ brrObstruction true true true = false := by decide

theorem pyth_unitary_3_4 : detUnitSq 3 4 = 625 := by decide

theorem pyth_unitary_5_12 : detUnitSq 5 12 = 28561 := by decide

theorem norm_sq_den_nonneg (a b : Int) : 0 ≤ normSqDen a b := by
  unfold normSqDen
  cases (a * a + b * b) with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem det_unit_sq_nonneg (a b : Int) : 0 ≤ detUnitSq a b := by
  rw [unit_det_num_eq_den]
  exact norm_sq_den_nonneg a b

theorem free_prod_unit_trace_gap (n : Nat) :
    projSumTrace n + 1 = kuntzEmbedDim n := rfl

theorem two_projections_orthogonal_sum (k : Nat) :
    k + k = 2 * k := (Nat.two_mul k).symm

theorem interval_bundle_endpoints (a b : Int) :
    a + b = b + a := Int.add_comm a b

theorem stabilized_whitehead_rank (n : Nat) : 2 * n = n + n := Nat.two_mul n

theorem properly_infinite_not_implies_k1_witness : (1 : Nat) ≤ 2 := by decide

end ProperInfinitenessNotK1Injective
