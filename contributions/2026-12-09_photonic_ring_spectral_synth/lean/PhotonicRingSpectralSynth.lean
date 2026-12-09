/-
  PhotonicRingSpectralSynth (arXiv:2612.10367)
  Zero-dependency Init-only constructive formalization of directional coupler
  unitarity, all-pass ring passivity numerator gap, critical coupling, and
  spectral synthesis MSE nonnegativity.
-/

namespace PhotonicRingSpectralSynth

def couplerOutSqSum (t k ar ai br bi : Int) : Int :=
  (t * ar - k * bi) * (t * ar - k * bi) + (t * ai + k * br) * (t * ai + k * br) +
  ((t * br - k * ai) * (t * br - k * ai) + (k * ar + t * bi) * (k * ar + t * bi))

def couplerInSqSum (ar ai br bi : Int) : Int :=
  ar * ar + ai * ai + (br * br + bi * bi)

theorem sq_sub_expand (a b : Int) :
    (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
  have s1 : a * a - a * b = a * a + -(a * b) := Int.sub_eq_add_neg
  have s2 : a * b - b * b = a * b + -(b * b) := Int.sub_eq_add_neg
  have s3 : (a * a - a * b) - (a * b - b * b) = (a * a - a * b) + -(a * b - b * b) := Int.sub_eq_add_neg
  have s4 : (a * a + b * b) - 2 * (a * b) = (a * a + b * b) + -(2 * (a * b)) := Int.sub_eq_add_neg
  rw [s3, s1, s2, Int.neg_add, Int.neg_neg, s4, Int.two_mul, Int.neg_add]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b),
      ← Int.add_assoc (-(a * b)) (-(a * b)) (b * b),
      Int.add_comm (-(a * b) + -(a * b)) (b * b),
      ← Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]

theorem sq_add_expand (c d : Int) :
    (c + d) * (c + d) = (c * c + d * d) + 2 * (c * d) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm d c, Int.two_mul]
  rw [Int.add_assoc (c * c) (c * d) (c * d + d * d),
      ← Int.add_assoc (c * d) (c * d) (d * d),
      Int.add_comm (c * d + c * d) (d * d),
      ← Int.add_assoc (c * c) (d * d) (c * d + c * d)]

theorem sq_sub_add_sq_add (a b c d : Int) (h : a * b = c * d) :
    (a - b) * (a - b) + (c + d) * (c + d) = (a * a + b * b) + (c * c + d * d) := by
  rw [sq_sub_expand, sq_add_expand, h]
  have s1 : (a * a + b * b) - 2 * (c * d) = (a * a + b * b) + -(2 * (c * d)) := Int.sub_eq_add_neg
  rw [s1, Int.add_assoc (a * a + b * b) (-(2 * (c * d))) (c * c + d * d + 2 * (c * d)),
      Int.add_comm (c * c + d * d) (2 * (c * d)),
      ← Int.add_assoc (-(2 * (c * d))) (2 * (c * d)) (c * c + d * d),
      Int.add_left_neg, Int.zero_add]

theorem real_pair_unitary (t k u v : Int) :
    (t * u - k * v) * (t * u - k * v) + (k * u + t * v) * (k * u + t * v) =
      (t * t + k * k) * (u * u + v * v) := by
  have h : (t * u) * (k * v) = (k * u) * (t * v) := by
    rw [Int.mul_assoc t u (k * v), Int.mul_left_comm u k v, ← Int.mul_assoc t k (u * v),
        Int.mul_comm t k, Int.mul_assoc k t (u * v), Int.mul_left_comm t u v, ← Int.mul_assoc k u (t * v)]
  rw [sq_sub_add_sq_add (t * u) (k * v) (k * u) (t * v) h]
  have p1 : (t * u) * (t * u) = (t * t) * (u * u) := by
    rw [Int.mul_assoc, Int.mul_left_comm u t u, ← Int.mul_assoc]
  have p2 : (k * v) * (k * v) = (k * k) * (v * v) := by
    rw [Int.mul_assoc, Int.mul_left_comm v k v, ← Int.mul_assoc]
  have p3 : (k * u) * (k * u) = (k * k) * (u * u) := by
    rw [Int.mul_assoc, Int.mul_left_comm u k u, ← Int.mul_assoc]
  have p4 : (t * v) * (t * v) = (t * t) * (v * v) := by
    rw [Int.mul_assoc, Int.mul_left_comm v t v, ← Int.mul_assoc]
  rw [p1, p2, p3, p4]
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  rw [Int.add_comm (k * k * (u * u)) (t * t * (v * v)),
      Int.add_assoc (t * t * (u * u)) (k * k * (v * v)) (t * t * (v * v) + k * k * (u * u)),
      Int.add_left_comm (k * k * (v * v)) (t * t * (v * v)) (k * k * (u * u)),
      ← Int.add_assoc (t * t * (u * u)) (t * t * (v * v)) (k * k * (v * v) + k * k * (u * u)),
      Int.add_comm (k * k * (v * v)) (k * k * (u * u))]

theorem coupler_energy_conservation (t k ar ai br bi : Int) :
    couplerOutSqSum t k ar ai br bi = (t * t + k * k) * couplerInSqSum ar ai br bi := by
  dsimp [couplerOutSqSum, couplerInSqSum]
  have h1 := real_pair_unitary t k ar bi
  have h2 := real_pair_unitary t k br ai
  have hre : ((t * ar - k * bi) * (t * ar - k * bi) + (t * ai + k * br) * (t * ai + k * br)) +
      ((t * br - k * ai) * (t * br - k * ai) + (k * ar + t * bi) * (k * ar + t * bi)) =
      ((t * ar - k * bi) * (t * ar - k * bi) + (k * ar + t * bi) * (k * ar + t * bi)) +
      ((t * br - k * ai) * (t * br - k * ai) + (t * ai + k * br) * (t * ai + k * br)) := by
    have swap4 : ∀ (A B C D : Int), (A + B) + (C + D) = (A + D) + (C + B) := by
      intro A B C D
      rw [Int.add_comm C D, Int.add_assoc A B (D + C), Int.add_left_comm B D C,
          ← Int.add_assoc A D (B + C), Int.add_comm B C]
    exact swap4 _ _ _ _
  rw [hre]
  have h2b : (t * br - k * ai) * (t * br - k * ai) + (t * ai + k * br) * (t * ai + k * br) =
      (t * t + k * k) * (br * br + ai * ai) := by
    rw [Int.add_comm (t * ai) (k * br)]
    exact h2
  rw [h1, h2b, ← Int.mul_add, Int.add_assoc (ar * ar) (bi * bi) (br * br + ai * ai),
      Int.add_comm (bi * bi) (br * br + ai * ai), Int.add_assoc (br * br) (ai * ai) (bi * bi),
      Int.add_left_comm (br * br) (ai * ai) (bi * bi),
      Int.add_comm (br * br) (bi * bi),
      ← Int.add_assoc (ar * ar) (ai * ai) (bi * bi + br * br)]

theorem coupler_unitary_when_norm_one (t k ar ai br bi : Int) (hu : t * t + k * k = 1) :
    couplerOutSqSum t k ar ai br bi = couplerInSqSum ar ai br bi := by
  rw [coupler_energy_conservation, hu, Int.one_mul]

theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hnx : 0 <= -x := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hnx hnx

theorem coupler_in_sq_nonneg (ar ai br bi : Int) :
    0 <= couplerInSqSum ar ai br bi := by
  dsimp [couplerInSqSum]
  exact Int.add_nonneg (Int.add_nonneg (sq_nonneg_int ar) (sq_nonneg_int ai))
    (Int.add_nonneg (sq_nonneg_int br) (sq_nonneg_int bi))

theorem coupler_out_sq_nonneg (t k ar ai br bi : Int) :
    0 <= couplerOutSqSum t k ar ai br bi := by
  rw [coupler_energy_conservation]
  exact Int.mul_nonneg (Int.add_nonneg (sq_nonneg_int t) (sq_nonneg_int k))
    (coupler_in_sq_nonneg ar ai br bi)

theorem ring_passivity_identity (tr a s : Int) (hs : s * s = 1) :
    (1 - tr * a * s) * (1 - tr * a * s) - (tr - a * s) * (tr - a * s) =
      (1 - tr * tr) * (1 - a * a) := by
  rw [sq_sub_expand 1 (tr * a * s), sq_sub_expand tr (a * s)]
  have h1 : (1 : Int) * 1 = 1 := rfl
  have h2 : (tr * a * s) * (tr * a * s) = (tr * tr) * (a * a) := by
    have hx : (tr * a * s) * (tr * a * s) = ((tr * a) * (tr * a)) * (s * s) := by
      rw [Int.mul_assoc (tr * a) s (tr * a * s), Int.mul_left_comm s (tr * a) s,
          ← Int.mul_assoc (tr * a) (tr * a) (s * s)]
    rw [hx, hs, Int.mul_one, Int.mul_assoc tr a (tr * a), Int.mul_left_comm a tr a, ← Int.mul_assoc]
  have h3 : (a * s) * (a * s) = a * a := by
    have hy : (a * s) * (a * s) = (a * a) * (s * s) := by
      rw [Int.mul_assoc a s (a * s), Int.mul_left_comm s a s, ← Int.mul_assoc a a (s * s)]
    rw [hy, hs, Int.mul_one]
  have h4 : 2 * (1 * (tr * a * s)) = 2 * (tr * (a * s)) := by
    rw [Int.one_mul, Int.mul_assoc]
  rw [h1, h2, h3, h4]
  have sA : ∀ (u v w : Int), (u - w) - (v - w) = u - v := by
    intro u v w
    have sa : u - w = u + -w := Int.sub_eq_add_neg
    have sb : v - w = v + -w := Int.sub_eq_add_neg
    have sc : (u - w) - (v - w) = (u - w) + -(v - w) := Int.sub_eq_add_neg
    have sd : u - v = u + -v := Int.sub_eq_add_neg
    rw [sc, sa, sb, Int.neg_add, Int.neg_neg, sd, Int.add_assoc u (-w) (-v + w),
        Int.add_comm (-v) w, ← Int.add_assoc (-w) w (-v), Int.add_left_neg, Int.zero_add]
  rw [sA (1 + tr * tr * (a * a)) (tr * tr + a * a) (2 * (tr * (a * s)))]
  rw [Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_one]
  have sa : (1 - a * a) - (tr * tr - tr * tr * (a * a)) =
      (1 + tr * tr * (a * a)) - (tr * tr + a * a) := by
    have p1 : (1 - a * a) - (tr * tr - tr * tr * (a * a)) = (1 - a * a) + -(tr * tr - tr * tr * (a * a)) := Int.sub_eq_add_neg
    have p2 : 1 - a * a = 1 + -(a * a) := Int.sub_eq_add_neg
    have p3 : tr * tr - tr * tr * (a * a) = tr * tr + -(tr * tr * (a * a)) := Int.sub_eq_add_neg
    have p4 : (1 + tr * tr * (a * a)) - (tr * tr + a * a) = (1 + tr * tr * (a * a)) + -(tr * tr + a * a) := Int.sub_eq_add_neg
    have n1 : -(tr * tr + -(tr * tr * (a * a))) = -(tr * tr) + -(-(tr * tr * (a * a))) := Int.neg_add
    have n2 : -(tr * tr + a * a) = -(tr * tr) + -(a * a) := Int.neg_add
    rw [p1, p2, p3, n1, Int.neg_neg, p4, n2]
    rw [Int.add_assoc 1 (-(a * a)) (-(tr * tr) + tr * tr * (a * a)),
        Int.add_comm (-(a * a)) (-(tr * tr) + tr * tr * (a * a)),
        Int.add_comm (-(tr * tr)) (tr * tr * (a * a)),
        Int.add_assoc (tr * tr * (a * a)) (-(tr * tr)) (-(a * a)),
        ← Int.add_assoc 1 (tr * tr * (a * a)) (-(tr * tr) + -(a * a))]
  exact sa.symm

theorem ring_critical_coupling (a : Int) : a - a * 1 = 0 := by
  rw [Int.mul_one, Int.sub_self]

theorem ring_passivity_nonneg (tr a s : Int) (hs : s * s = 1)
    (htr : tr * tr <= 1) (ha : a * a <= 1) :
    0 <= (1 - tr * a * s) * (1 - tr * a * s) - (tr - a * s) * (tr - a * s) := by
  rw [ring_passivity_identity tr a s hs]
  exact Int.mul_nonneg (Int.sub_nonneg.mpr htr) (Int.sub_nonneg.mpr ha)

theorem ring_anti_critical_zero (tr a : Int) (h : tr = -a) :
    tr - a * (-1) = 0 := by
  have hn : a * (-1) = -a := Int.mul_neg_one a
  rw [hn, h, Int.sub_self]

theorem mse_term_nonneg (x y : Int) : 0 <= (x - y) * (x - y) :=
  sq_nonneg_int (x - y)

theorem mse_sum2_nonneg (e1 e2 : Int) : 0 <= e1 * e1 + e2 * e2 :=
  Int.add_nonneg (sq_nonneg_int e1) (sq_nonneg_int e2)

theorem mse_exact_zero (y : Int) : (y - y) * (y - y) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem mse_symm (x y : Int) : (x - y) * (x - y) = (y - x) * (y - x) := by
  have hn : -(x - y) = y - x := Int.neg_sub x y
  rw [← hn, Int.neg_mul_neg]

theorem pythagorean_coupler_345 :
    (4 : Int) * 4 + 3 * 3 = 5 * 5 := by
  decide

theorem concrete_coupler_power_345 :
    couplerOutSqSum 4 3 1 2 3 4 = 25 * couplerInSqSum 1 2 3 4 := by
  rw [coupler_energy_conservation]
  have h : (4 : Int) * 4 + 3 * 3 = 25 := by decide
  rw [h]

theorem mse_lower_bound_of_gap (x y g : Int) (hg : g <= x - y) (hgn : 0 <= g) :
    g * g <= (x - y) * (x - y) :=
  Int.mul_le_mul hg hg hgn (Int.le_trans hgn hg)

end PhotonicRingSpectralSynth
