namespace CausalNonidentifiabilityScmPairs

/-- Interventional disparity `pDo1 - pDo2` between two observationally equivalent SCMs. -/
def interventionGap (pDo1 pDo2 : Int) : Int := pDo1 - pDo2

/-- Confounder observational mixture `w0 * p0 + w1 * p1`. -/
def obsMixture (w0 p0 w1 p1 : Int) : Int := w0 * p0 + w1 * p1

/-- Complement probability `den - num` for positive binary outcomes. -/
def probComplement (den num : Int) : Int := den - num

theorem interventionGap_antisymm (p1 p2 : Int) :
    interventionGap p1 p2 = -(interventionGap p2 p1) := by
  dsimp [interventionGap]
  rw [Int.neg_sub]

theorem interventionGap_zero_identifiable (p : Int) : interventionGap p p = 0 := by
  dsimp [interventionGap]
  exact Int.sub_self p

theorem interventionGap_nonzero_witness {p1 p2 : Int} (h : p1 < p2) :
    0 < -(interventionGap p1 p2) := by
  rw [← interventionGap_antisymm p2 p1]
  exact Int.sub_pos.mpr h

theorem obsMixture_invariant_balanced_shift (d p0 p1 : Int) :
    obsMixture 1 (p0 + 3 * d) 3 (p1 - d) = obsMixture 1 p0 3 p1 := by
  dsimp [obsMixture]
  rw [Int.one_mul, Int.one_mul, Int.mul_sub 3 p1 d]
  rw [Int.sub_eq_add_neg (a := 3 * p1) (b := 3 * d)]
  rw [Int.add_assoc p0 (3 * d) (3 * p1 + -(3 * d)), Int.add_comm (3 * p1) (-(3 * d))]
  rw [← Int.add_assoc (3 * d) (-(3 * d)) (3 * p1), Int.add_right_neg, Int.zero_add]

theorem obsMixture_strict_shift_do (p0 p1 d : Int) :
    obsMixture 1 (p0 + 3 * d) 1 (p1 - d) = obsMixture 1 p0 1 p1 + 2 * d := by
  dsimp [obsMixture]
  rw [Int.one_mul, Int.one_mul, Int.one_mul, Int.one_mul]
  rw [Int.sub_eq_add_neg (a := p1) (b := d)]
  rw [Int.add_assoc p0 (3 * d) (p1 + -d)]
  rw [Int.add_comm (3 * d) (p1 + -d), Int.add_assoc p1 (-d) (3 * d)]
  have h2 : -d + 3 * d = 2 * d := by
    have h3 : 3 * d = d + 2 * d := by
      have h12 : (3 : Int) = 1 + 2 := rfl
      rw [h12, Int.add_mul 1 2 d, Int.one_mul]
    rw [h3, ← Int.add_assoc (-d) d (2 * d), Int.add_left_neg, Int.zero_add]
  rw [h2, ← Int.add_assoc p0 p1 (2 * d)]

theorem obsMixture_nonneg {w0 p0 w1 p1 : Int}
    (hw0 : 0 <= w0) (hp0 : 0 <= p0) (hw1 : 0 <= w1) (hp1 : 0 <= p1) :
    0 <= obsMixture w0 p0 w1 p1 := by
  dsimp [obsMixture]
  exact Int.add_nonneg (Int.mul_nonneg hw0 hp0) (Int.mul_nonneg hw1 hp1)

theorem probComplement_involution (den num : Int) :
    probComplement den (probComplement den num) = num := by
  dsimp [probComplement]
  rw [Int.sub_eq_add_neg (a := den) (b := den - num), Int.sub_eq_add_neg (a := den) (b := num)]
  rw [Int.neg_add (a := den) (b := -num), Int.neg_neg]
  rw [← Int.add_assoc den (-den) num, Int.add_right_neg, Int.zero_add]

theorem probComplement_nonneg {den num : Int} (h : num <= den) :
    0 <= probComplement den num := Int.sub_nonneg.mpr h

theorem dag_extension_preserves_eq (p1 p2 q : Int) (h : p1 = p2) :
    p1 * q = p2 * q := by
  rw [h]

theorem dag_extension_pos_strict {p q : Int} (hp : 0 < p) (hq : 0 < q) :
    0 < p * q := Int.mul_pos hp hq

theorem marginal_sum_symm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem missingness_indicator_binary_complement (r : Int) (h : r <= 1) : 0 <= 1 - r :=
  Int.sub_nonneg.mpr h

theorem scm_var_count_pos {v : Nat} (hv : 1 <= v) : 0 < v := hv

theorem dag_edge_add_monotone {e1 e2 : Nat} (h : e1 <= e2) : e1 <= e2 + 1 :=
  Nat.le_trans h (Nat.le_succ e2)

theorem tv_separation_sq_nonneg (a b : Int) : 0 <= (a - b) * (a - b) := by
  cases Int.le_total 0 (a - b) with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -(a - b) := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem conditional_den_pos {d : Int} (hd : 0 < d) : 0 < 2 * d :=
  Int.mul_pos (by decide : (0 : Int) < 2) hd

theorem intervention_do_scale (k p1 p2 : Int) :
    k * interventionGap p1 p2 = interventionGap (k * p1) (k * p2) := by
  dsimp [interventionGap]
  exact Int.mul_sub k p1 p2

theorem elementary_witness_offset_strict : (2 : Int) < 3 := by decide

theorem counterfactual_joint_assoc (a b c : Int) : a + b + c = a + (b + c) :=
  Int.add_assoc a b c

theorem identifiable_zero_gap_eq (p1 p2 : Int) (h : p1 - p2 = 0) :
    p2 - p1 = 0 := by
  rw [← Int.neg_sub p1 p2, h, Int.neg_zero]

end CausalNonidentifiabilityScmPairs
