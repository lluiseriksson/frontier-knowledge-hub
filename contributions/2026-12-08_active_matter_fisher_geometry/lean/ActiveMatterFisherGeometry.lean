namespace ActiveMatterFisherGeometry

/-- Fisher matrix entry numerator `s1 * s2`. -/
def fisherEntry (s1 s2 : Int) : Int := s1 * s2

/-- Mixing variance polynomial scaled `4 * w * (den - w)`. -/
def mixFisherScaled (nAgents phiDeriv w den : Int) : Int :=
  (nAgents * nAgents) * (phiDeriv * phiDeriv) * (w * (den - w))

/-- Replica additivity linear scale `nRep * g1`. -/
def fisherReplica (nRep g1 : Int) : Int := nRep * g1

theorem fisherEntry_symm (s1 s2 : Int) : fisherEntry s1 s2 = fisherEntry s2 s1 :=
  Int.mul_comm s1 s2

theorem fisherEntry_diag_nonneg (s : Int) : 0 <= fisherEntry s s := by
  dsimp [fisherEntry]
  cases Int.le_total 0 s with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -s := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem fisherEntry_cauchy_det_nonneg (a1 a2 b1 b2 : Int) :
    0 <= (a1 * a1 + b1 * b1) * (a2 * a2 + b2 * b2) - (a1 * a2 + b1 * b2) * (a1 * a2 + b1 * b2) := by
  have hsq : ∀ p q : Int, (p * q) * (p * q) = (p * p) * (q * q) := by
    intro p q
    rw [Int.mul_assoc p q (p * q), Int.mul_comm q (p * q), Int.mul_assoc p q q, ← Int.mul_assoc p p (q * q)]
  have hcross : a1 * a2 * (b1 * b2) = a1 * b2 * (b1 * a2) := by
    rw [Int.mul_assoc a1 a2 (b1 * b2), Int.mul_comm a2 (b1 * b2)]
    rw [Int.mul_assoc b1 b2 a2, Int.mul_comm b1 (b2 * a2)]
    rw [← Int.mul_assoc a1 (b2 * a2) b1, ← Int.mul_assoc a1 b2 a2]
    rw [Int.mul_assoc (a1 * b2) a2 b1, Int.mul_comm a2 b1]
  have hidAdd : (a1 * a1 + b1 * b1) * (a2 * a2 + b2 * b2) =
      (a1 * a2 + b1 * b2) * (a1 * a2 + b1 * b2) + (a1 * b2 - b1 * a2) * (a1 * b2 - b1 * a2) := by
    have hadd : ∀ u v : Int, (u + v) * (u + v) = (u * u + v * v) + 2 * (u * v) := by
      intro u v
      rw [Int.add_mul u v (u + v), Int.mul_add u u v, Int.mul_add v u v, Int.mul_comm v u]
      rw [Int.add_assoc (u * u) (u * v) (u * v + v * v), ← Int.add_assoc (u * v) (u * v) (v * v)]
      rw [← Int.two_mul (u * v)]
      rw [Int.add_comm (2 * (u * v)) (v * v), ← Int.add_assoc (u * u) (v * v) (2 * (u * v))]
    have hsub : ∀ u v : Int, (u - v) * (u - v) = (u * u + v * v) - 2 * (u * v) := by
      intro u v
      rw [Int.sub_mul u v (u - v), Int.mul_sub u u v, Int.mul_sub v u v, Int.mul_comm v u]
      rw [Int.sub_eq_add_neg (a := u * u - u * v) (b := u * v - v * v)]
      rw [Int.sub_eq_add_neg (a := u * v) (b := v * v), Int.neg_add (a := u * v) (b := -(v * v)), Int.neg_neg]
      rw [Int.sub_eq_add_neg (a := u * u) (b := u * v)]
      rw [← Int.add_assoc (u * u + -(u * v)) (-(u * v)) (v * v), Int.add_assoc (u * u) (-(u * v)) (-(u * v))]
      have h2n : -(u * v) + -(u * v) = -(2 * (u * v)) := by
        rw [← Int.neg_add (a := u * v) (b := u * v), ← Int.two_mul (u * v)]
      rw [h2n, Int.add_assoc (u * u) (-(2 * (u * v))) (v * v)]
      rw [Int.add_comm (-(2 * (u * v))) (v * v), ← Int.add_assoc (u * u) (v * v) (-(2 * (u * v)))]
      rw [← Int.sub_eq_add_neg (a := u * u + v * v) (b := 2 * (u * v))]
    rw [hadd (a1 * a2) (b1 * b2), hsub (a1 * b2) (b1 * a2)]
    rw [hsq a1 a2, hsq b1 b2, hsq a1 b2, hsq b1 a2, ← hcross]
    rw [Int.sub_eq_add_neg (a := a1 * a1 * (b2 * b2) + b1 * b1 * (a2 * a2)) (b := 2 * (a1 * a2 * (b1 * b2)))]
    rw [Int.add_assoc (a1 * a1 * (a2 * a2) + b1 * b1 * (b2 * b2)) (2 * (a1 * a2 * (b1 * b2))) ((a1 * a1 * (b2 * b2) + b1 * b1 * (a2 * a2)) + -(2 * (a1 * a2 * (b1 * b2))))]
    rw [Int.add_comm (a1 * a1 * (b2 * b2) + b1 * b1 * (a2 * a2)) (-(2 * (a1 * a2 * (b1 * b2))))]
    rw [← Int.add_assoc (2 * (a1 * a2 * (b1 * b2))) (-(2 * (a1 * a2 * (b1 * b2)))) (a1 * a1 * (b2 * b2) + b1 * b1 * (a2 * a2))]
    rw [Int.add_right_neg, Int.zero_add]
    rw [Int.add_assoc (a1 * a1 * (a2 * a2)) (b1 * b1 * (b2 * b2)) (a1 * a1 * (b2 * b2) + b1 * b1 * (a2 * a2))]
    rw [Int.add_comm (b1 * b1 * (b2 * b2)) (a1 * a1 * (b2 * b2) + b1 * b1 * (a2 * a2))]
    rw [Int.add_assoc (a1 * a1 * (b2 * b2)) (b1 * b1 * (a2 * a2)) (b1 * b1 * (b2 * b2))]
    rw [← Int.add_assoc (a1 * a1 * (a2 * a2)) (a1 * a1 * (b2 * b2)) (b1 * b1 * (a2 * a2) + b1 * b1 * (b2 * b2))]
    rw [← Int.mul_add (a1 * a1) (a2 * a2) (b2 * b2), ← Int.mul_add (b1 * b1) (a2 * a2) (b2 * b2)]
    rw [← Int.add_mul (a1 * a1) (b1 * b1) (a2 * a2 + b2 * b2)]
  have hid : (a1 * a1 + b1 * b1) * (a2 * a2 + b2 * b2) - (a1 * a2 + b1 * b2) * (a1 * a2 + b1 * b2) =
      (a1 * b2 - b1 * a2) * (a1 * b2 - b1 * a2) := by
    rw [hidAdd, Int.add_comm ((a1 * a2 + b1 * b2) * (a1 * a2 + b1 * b2)) ((a1 * b2 - b1 * a2) * (a1 * b2 - b1 * a2)), Int.add_sub_cancel]
  rw [hid]
  exact fisherEntry_diag_nonneg (a1 * b2 - b1 * a2)

theorem mixFisherScaled_nonneg (n phiDeriv : Int) {w den : Int} (hw : 0 <= w) (hd : w <= den) :
    0 <= mixFisherScaled n phiDeriv w den := by
  dsimp [mixFisherScaled]
  exact Int.mul_nonneg (Int.mul_nonneg (fisherEntry_diag_nonneg n) (fisherEntry_diag_nonneg phiDeriv))
    (Int.mul_nonneg hw (Int.sub_nonneg.mpr hd))

theorem mixFisherScaled_symm_weight (n phiDeriv w den : Int) :
    mixFisherScaled n phiDeriv (den - w) den = mixFisherScaled n phiDeriv w den := by
  dsimp [mixFisherScaled]
  rw [Int.sub_eq_add_neg (a := den) (b := den - w), Int.sub_eq_add_neg (a := den) (b := w)]
  rw [Int.neg_add (a := den) (b := -w), Int.neg_neg]
  rw [← Int.add_assoc den (-den) w, Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg (a := den) (b := w), Int.mul_comm (den - w) w]

theorem mixFisherScaled_zero_pure (n phiDeriv den : Int) :
    mixFisherScaled n phiDeriv 0 den = 0 := by
  dsimp [mixFisherScaled]
  rw [Int.zero_mul, Int.mul_zero]

theorem mixFisherScaled_unit_pure (n phiDeriv den : Int) :
    mixFisherScaled n phiDeriv den den = 0 := by
  dsimp [mixFisherScaled]
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem mixFisherScaled_even_agents (n phiDeriv w den : Int) :
    mixFisherScaled (-n) phiDeriv w den = mixFisherScaled n phiDeriv w den := by
  dsimp [mixFisherScaled]
  rw [Int.neg_mul_neg n n]

theorem fisherReplica_add (n1 n2 g1 : Int) :
    fisherReplica (n1 + n2) g1 = fisherReplica n1 g1 + fisherReplica n2 g1 := by
  dsimp [fisherReplica]
  exact Int.add_mul n1 n2 g1

theorem fisherReplica_nonneg {nRep g1 : Int} (hn : 0 <= nRep) (hg : 0 <= g1) :
    0 <= fisherReplica nRep g1 := Int.mul_nonneg hn hg

theorem score_tangent_conservation (d1 d2 : Int) (h : d1 + d2 = 0) : d2 = -d1 := by
  have h1 : d1 + d2 = d1 + (-d1) := by rw [h, Int.add_right_neg]
  exact Int.add_left_cancel h1

theorem noneq_entropy_prod_nonneg {f g : Int} (hf : 0 <= f) (hg : 0 <= g) :
    0 <= f * g := Int.mul_nonneg hf hg

theorem chate_order_param_bound (a b : Int) : a + b = b + a := Int.add_comm a b

theorem critical_scaling_double_agents (n : Int) :
    (2 * n) * (2 * n) = 4 * (n * n) := by
  have h4 : (2 : Int) * 2 = 4 := rfl
  rw [← Int.mul_assoc (2 * n) 2 n, Int.mul_assoc 2 n 2, Int.mul_comm n 2]
  rw [← Int.mul_assoc 2 2 n, h4, Int.mul_assoc 4 n n]

theorem metric_trace_sum_nonneg {g11 g22 : Int} (h1 : 0 <= g11) (h2 : 0 <= g22) :
    0 <= g11 + g22 := Int.add_nonneg h1 h2

theorem param_count_dim_pos {p : Nat} (hp : 1 <= p) : 0 < p * p :=
  Nat.mul_pos hp hp

theorem transition_exponent_diff {a b : Int} (h : a <= b) : 0 <= b - a :=
  Int.sub_nonneg.mpr h

theorem replica_count_monotone {n1 n2 : Nat} (h : n1 <= n2) : n1 <= n2 + 1 :=
  Nat.le_trans h (Nat.le_succ n2)

theorem probability_simplex_complement {p s : Int} (h : p <= s) : 0 <= s - p :=
  Int.sub_nonneg.mpr h

theorem active_noise_variance_nonneg (xi : Int) : 0 <= xi * xi :=
  fisherEntry_diag_nonneg xi

end ActiveMatterFisherGeometry
