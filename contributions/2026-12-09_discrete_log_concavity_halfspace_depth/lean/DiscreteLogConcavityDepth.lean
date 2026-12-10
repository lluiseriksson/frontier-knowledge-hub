-- DiscreteLogConcavityDepth.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09896

namespace DiscreteLogConcavityDepth

def binLogConcGap (n k : Int) : Int := (k + 1) * (n - k + 1) - k * (n - k)

def quadChordGap (m k : Int) : Int := m * m - (k * k + (2 * k + 1) * (m - k))

def jensenQuadGap (t T x y : Int) : Int :=
  (T - t) * T * (x * x) + t * T * (y * y) - ((T - t) * x + t * y) * ((T - t) * x + t * y)

theorem binLogConcGap_exact (n k : Int) :
    binLogConcGap n k = n + 1 := by
  dsimp [binLogConcGap]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_neg, Int.one_mul, Int.mul_one, Int.neg_add, Int.neg_neg]
  have ha : k * n + n + (-(k * k) + -k) + (k + 1) + (-(k * n) + k * k) =
      (k * n + -(k * n)) + (k * k + -(k * k)) + (k + -k) + (n + 1) := by ac_rfl
  rw [ha]
  simp only [Int.add_right_neg, Int.zero_add]

theorem binLogConcGap_pos (n k : Int) (hn : 0 <= n) :
    0 < binLogConcGap n k := by
  rw [binLogConcGap_exact]
  have ha := Int.add_le_add_right hn 1
  rw [Int.zero_add] at ha
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ha

theorem binLogConcGap_strictMono_n (n1 n2 k : Int) (h : n1 < n2) :
    binLogConcGap n1 k < binLogConcGap n2 k := by
  rw [binLogConcGap_exact, binLogConcGap_exact]
  exact Int.add_lt_add_right h 1

theorem quadChordGap_factor (m k : Int) :
    quadChordGap m k = (m - k) * (m - k - 1) := by
  dsimp [quadChordGap]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.one_mul, Int.mul_one, Int.neg_add, Int.neg_neg]
  have h2 : 2 * k * m = k * m + m * k := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm m k]
  have h2k : 2 * k * k = k * k + k * k := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_mul]
  rw [h2, h2k, Int.neg_add]
  have hx : m * m + (-(k * k) + (-(k * m) + -(m * k) + -m + (k * k + k * k + k))) =
      m * m + -(k * m) + (-(m * k) + k * k) + (-m + k) + (k * k + -(k * k)) := by ac_rfl
  rw [hx, Int.add_right_neg, Int.add_zero]

theorem quadChordGap_at_k (k : Int) :
    quadChordGap k k = 0 := by
  rw [quadChordGap_factor, Int.sub_self, Int.zero_mul]

theorem quadChordGap_at_k1 (k : Int) :
    quadChordGap (k + 1) k = 0 := by
  rw [quadChordGap_factor]
  have h : (k + 1) - k - 1 = 0 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    have ha : k + 1 + -k + -1 = (k + -k) + (1 + -1) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_right_neg, Int.add_zero]
  rw [h, Int.mul_zero]

theorem quadChordGap_half_shift (k : Int) :
    quadChordGap (k + 2) k = 2 := by
  rw [quadChordGap_factor]
  have h1 : k + 2 - k = 2 := by
    rw [Int.sub_eq_add_neg]
    have ha : k + 2 + -k = 2 + (k + -k) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_zero]
  rw [h1]
  have h2 : (2 : Int) - 1 = 1 := rfl
  rw [h2, Int.mul_one]

theorem quadChordGap_below_k (k : Int) :
    quadChordGap (k - 1) k = 2 := by
  rw [quadChordGap_factor]
  have h1 : k - 1 - k = -1 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    have ha : k + -1 + -k = -1 + (k + -k) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_zero]
  have h2 : (-1 : Int) - 1 = -2 := rfl
  rw [h1, h2]
  rfl

theorem jensenQuadGap_factor (t T x y : Int) :
    jensenQuadGap t T x y = t * (T - t) * ((x - y) * (x - y)) := by
  dsimp [jensenQuadGap]
  have hxy : (x - y) * (x - y) = x * x + y * y + -(2 * x * y) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have h2 : 2 * x * y = x * y + y * x := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm y x]
    rw [h2, Int.neg_add]
    ac_rfl
  rw [hxy]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
  have h2 : 2 * x * y = x * y + y * x := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm y x]
  rw [h2]
  simp only [Int.mul_add, Int.neg_add]
  have m1 : T * x * (T * x) = T * T * (x * x) := by ac_rfl
  have m2 : t * x * (T * x) = t * T * (x * x) := by ac_rfl
  have m3 : t * y * (T * x) = t * T * (x * y) := by ac_rfl
  have m4 : T * x * (t * x) = t * T * (x * x) := by ac_rfl
  have m5 : t * x * (t * x) = t * t * (x * x) := by ac_rfl
  have m6 : t * y * (t * x) = t * t * (x * y) := by ac_rfl
  have m7 : T * x * (t * y) = t * T * (x * y) := by ac_rfl
  have m8 : t * x * (t * y) = t * t * (x * y) := by ac_rfl
  have m9 : t * y * (t * y) = t * t * (y * y) := by ac_rfl
  rw [m1, m2, m3, m4, m5, m6, m7, m8, m9]
  have ha : T * T * (x * x) + -(t * T * (x * x)) + t * T * (y * y) +
      (-(T * T * (x * x)) + t * T * (x * x) + -(t * T * (x * y)) +
       (t * T * (x * x) + -(t * t * (x * x)) + t * t * (x * y)) +
       (-(t * T * (x * y)) + t * t * (x * y) + -(t * t * (y * y)))) =
      (T * T * (x * x) + -(T * T * (x * x))) + (t * T * (x * x) + -(t * T * (x * x))) +
      (t * T * (x * x) + -(t * t * (x * x)) + (t * T * (y * y) + -(t * t * (y * y))) +
       (-(t * T * (x * y)) + -(t * T * (x * y)) + (t * t * (x * y) + t * t * (x * y)))) := by ac_rfl
  rw [ha]
  simp only [Int.add_right_neg, Int.zero_add]
  have hyx : y * x = x * y := Int.mul_comm y x
  rw [hyx]

theorem jensenQuadGap_nonneg (t T x y : Int) (ht : 0 <= t) (htT : t <= T) :
    0 <= jensenQuadGap t T x y := by
  rw [jensenQuadGap_factor]
  have hTt : 0 <= T - t := Int.sub_nonneg.mpr htT
  have hsq : 0 <= (x - y) * (x - y) := by
    if h : 0 <= x - y then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - (x - y) := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg (x - y) (x - y)]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.mul_nonneg (Int.mul_nonneg ht hTt) hsq

theorem jensenQuadGap_endpoint_0 (T x y : Int) :
    jensenQuadGap 0 T x y = 0 := by
  rw [jensenQuadGap_factor, Int.zero_mul, Int.zero_mul]

theorem jensenQuadGap_endpoint_T (T x y : Int) :
    jensenQuadGap T T x y = 0 := by
  rw [jensenQuadGap_factor, Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem jensenQuadGap_diag (t T x : Int) :
    jensenQuadGap t T x x = 0 := by
  rw [jensenQuadGap_factor, Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem jensenQuadGap_symm_xy (t T x y : Int) :
    jensenQuadGap t T y x = jensenQuadGap t T x y := by
  rw [jensenQuadGap_factor, jensenQuadGap_factor]
  have hf : y - x = -(x - y) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [hf, Int.neg_mul_neg]

theorem jensenQuadGap_symm_t (t T x y : Int) :
    jensenQuadGap (T - t) T x y = jensenQuadGap t T x y := by
  rw [jensenQuadGap_factor, jensenQuadGap_factor]
  have hf : T - (T - t) = t := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have ha : T + (-T + t) = (T + -T) + t := by ac_rfl
    rw [ha, Int.add_right_neg, Int.zero_add]
  rw [hf, Int.mul_comm (T - t) t]

theorem jensenQuadGap_midpoint (_T x y : Int) :
    jensenQuadGap 1 2 x y = (x - y) * (x - y) := by
  rw [jensenQuadGap_factor]
  have h1 : (1 : Int) * ((2 : Int) - 1) = 1 := rfl
  rw [h1, Int.one_mul]

theorem tukeyDepthDen_pos (n : Int) (hn : 0 <= n) :
    0 < n + 1 := by
  have ha := Int.add_le_add_right hn 1
  rw [Int.zero_add] at ha
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ha

theorem tukeyGap_scale_9 : (6 : Int) * 1 <= 9 := by decide

theorem logConc_bin6_mid : (20 : Int) * 20 >= 15 * 15 := by decide

theorem logConc_half_sq_min : (0 : Int) <= 4 := by decide

end DiscreteLogConcavityDepth
