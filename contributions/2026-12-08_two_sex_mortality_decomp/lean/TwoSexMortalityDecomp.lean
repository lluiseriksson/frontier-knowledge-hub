/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11141
  Angelos Alexopoulos — Coherent Two-Sex Mortality Level-Gap Orthogonal Decomposition
  (20 theorems, Init-only).
-/

namespace TwoSexMortalityDecomp

def mortF (twoL g : Int) : Int := twoL - g

def mortM (twoL g : Int) : Int := twoL + g

def covWeightSum (rho r1 r2 : Int) : Int := rho * r1 + (2 - rho) * r2

theorem tsm_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem mort_sum_eq (twoL g : Int) : mortF twoL g + mortM twoL g = 2 * twoL := by
  unfold mortF mortM
  rw [@Int.sub_eq_add_neg twoL g, Int.add_assoc twoL (-g) (twoL + g)]
  rw [Int.add_comm twoL g, <- Int.add_assoc (-g) g twoL, Int.add_left_neg, Int.zero_add]
  rw [Int.two_mul twoL]

theorem mort_diff_eq (twoL g : Int) : mortM twoL g - mortF twoL g = 2 * g := by
  unfold mortF mortM
  rw [@Int.sub_eq_add_neg (twoL + g) (twoL - g), @Int.neg_sub twoL g]
  rw [@Int.sub_eq_add_neg g twoL, Int.add_comm g (-twoL)]
  rw [Int.add_assoc twoL g (-twoL + g), Int.add_comm g (-twoL + g)]
  rw [<- Int.add_assoc twoL (-twoL + g) g, <- Int.add_assoc twoL (-twoL) g, Int.add_right_neg, Int.zero_add]
  rw [Int.two_mul g]

theorem mort_energy_identity (twoL g : Int) :
    mortF twoL g * mortF twoL g + mortM twoL g * mortM twoL g = 2 * (twoL * twoL + g * g) := by
  unfold mortF mortM
  rw [Int.sub_mul twoL g (twoL - g), Int.mul_sub twoL twoL g, Int.mul_sub g twoL g, Int.mul_comm g twoL]
  rw [Int.add_mul twoL g (twoL + g), Int.mul_add twoL twoL g, Int.mul_add g twoL g, Int.mul_comm g twoL]
  rw [Int.mul_add 2 (twoL * twoL) (g * g), Int.two_mul (twoL * twoL), Int.two_mul (g * g)]
  rw [@Int.sub_eq_add_neg (twoL * twoL - twoL * g) (twoL * g - g * g), @Int.neg_sub (twoL * g) (g * g)]
  rw [@Int.sub_eq_add_neg (twoL * twoL) (twoL * g), @Int.sub_eq_add_neg (g * g) (twoL * g)]
  have h1 : (twoL * twoL + -(twoL * g)) + (g * g + -(twoL * g)) = (twoL * twoL + g * g) + -(twoL * g + twoL * g) := by
    rw [Int.add_assoc (twoL * twoL) (-(twoL * g)) (g * g + -(twoL * g))]
    rw [Int.add_comm (-(twoL * g)) (g * g + -(twoL * g)), Int.add_assoc (g * g) (-(twoL * g)) (-(twoL * g))]
    rw [<- Int.add_assoc (twoL * twoL) (g * g) (-(twoL * g) + -(twoL * g)), <- @Int.neg_add (twoL * g) (twoL * g)]
  have h2 : (twoL * twoL + twoL * g) + (twoL * g + g * g) = (twoL * twoL + g * g) + (twoL * g + twoL * g) := by
    rw [Int.add_comm (twoL * g) (g * g), Int.add_assoc (twoL * twoL) (twoL * g) (g * g + twoL * g)]
    rw [Int.add_comm (twoL * g) (g * g + twoL * g), Int.add_assoc (g * g) (twoL * g) (twoL * g)]
    rw [<- Int.add_assoc (twoL * twoL) (g * g) (twoL * g + twoL * g)]
  rw [h1, h2]
  rw [Int.add_assoc (twoL * twoL + g * g) (-(twoL * g + twoL * g)) ((twoL * twoL + g * g) + (twoL * g + twoL * g))]
  rw [Int.add_comm (-(twoL * g + twoL * g)) ((twoL * twoL + g * g) + (twoL * g + twoL * g))]
  rw [Int.add_assoc (twoL * twoL + g * g) (twoL * g + twoL * g) (-(twoL * g + twoL * g)), Int.add_right_neg, Int.add_zero]
  rw [Int.add_assoc (twoL * twoL) (g * g) (twoL * twoL + g * g), <- Int.add_assoc (g * g) (twoL * twoL) (g * g)]
  rw [Int.add_comm (g * g) (twoL * twoL), Int.add_assoc (twoL * twoL) (g * g) (g * g)]
  rw [<- Int.add_assoc (twoL * twoL) (twoL * twoL) (g * g + g * g)]

theorem mort_no_gap (twoL : Int) : mortF twoL 0 = mortM twoL 0 := by
  unfold mortF mortM
  rw [Int.sub_zero, Int.add_zero]

theorem mort_neg_gap_swap (twoL g : Int) : mortF twoL (-g) = mortM twoL g := by
  unfold mortF mortM
  rw [@Int.sub_eq_add_neg twoL (-g), Int.neg_neg]

theorem mort_ordering {twoL g : Int} (hg : 0 <= g) : mortF twoL g <= mortM twoL g := by
  unfold mortF mortM
  exact Int.le_trans (Int.sub_le_sub_left hg twoL |> fun h => by rw [Int.sub_zero] at h; exact h)
    (Int.add_le_add_left hg twoL |> fun h => by rw [Int.add_zero] at h; exact h)

theorem mortF_anti_g {twoL g1 g2 : Int} (hg : g1 <= g2) : mortF twoL g2 <= mortF twoL g1 := by
  unfold mortF
  exact Int.sub_le_sub_left hg twoL

theorem mortM_mono_g {twoL g1 g2 : Int} (hg : g1 <= g2) : mortM twoL g1 <= mortM twoL g2 := by
  unfold mortM
  exact Int.add_le_add_left hg twoL

theorem mortF_mono_l {l1 l2 g : Int} (hl : l1 <= l2) : mortF l1 g <= mortF l2 g := by
  unfold mortF
  exact Int.sub_le_sub_right hl g

theorem mortM_mono_l {l1 l2 g : Int} (hl : l1 <= l2) : mortM l1 g <= mortM l2 g := by
  unfold mortM
  exact Int.add_le_add_right hl g

theorem covWeightSum_diag (rho r : Int) : covWeightSum rho r r = 2 * r := by
  unfold covWeightSum
  rw [<- Int.add_mul rho (2 - rho) r, Int.add_comm rho (2 - rho), Int.sub_add_cancel]

theorem covWeightSum_zero_rho (r1 r2 : Int) : covWeightSum 0 r1 r2 = 2 * r2 := by
  unfold covWeightSum
  rw [Int.zero_mul, Int.sub_zero, Int.zero_add]

theorem covWeightSum_two_rho (r1 r2 : Int) : covWeightSum 2 r1 r2 = 2 * r1 := by
  unfold covWeightSum
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem covWeightSum_balanced (r1 r2 : Int) : covWeightSum 1 r1 r2 = r1 + r2 := by
  unfold covWeightSum
  have h21 : (2 : Int) - 1 = 1 := rfl
  rw [h21, Int.one_mul, Int.one_mul]

theorem covWeightSum_nonneg {rho r1 r2 : Int}
    (hr0 : 0 <= rho) (hr2 : rho <= 2) (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= covWeightSum rho r1 r2 := by
  unfold covWeightSum
  exact Int.add_nonneg (Int.mul_nonneg hr0 h1) (Int.mul_nonneg (Int.sub_nonneg_of_le hr2) h2)

theorem mortF_sample : mortF 10 3 = 7 := rfl

theorem mortM_sample : mortM 10 3 = 13 := rfl

theorem mort_energy_sample : mortF 10 3 * mortF 10 3 + mortM 10 3 * mortM 10 3 = 218 := rfl

theorem covWeightSum_sample : covWeightSum 1 4 6 = 10 := rfl

end TwoSexMortalityDecomp
