/-
  Geodesic Matern Kernels: Exact 3-Point Metric CND Theorems (for d and d^2)
  & Sharp 4-Point Star Counterexample K_{1,3}

  Original paper: Zhaohui Li (arXiv:2612.02198, Prop. prop:window)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace GeodesicMaternCND

/-- **Theorem 1 (Universal 3-Point CND for `d`):**
    For any 3-point semimetric `(d12, d13, d23)` satisfying the triangle inequalities
    and any zero-sum weights `c1 + c2 + c3 = 0`,
    `2 * (c1 * c2 * d12 + c1 * c3 * d13 + c2 * c3 * d23) ≤ 0`,
    via the exact sum-of-squares identity
    `2 * (c1 c2 d12 + c1 c3 d13 + c2 c3 d23) = -(a c1^2 + b c2^2 + e c3^2)`. -/
theorem three_point_metric_cnd_sos (d12 d13 d23 c1 c2 c3 : Int)
    (hsum : c1 + c2 + c3 = 0) :
    2 * (c1 * c2 * d12 + c1 * c3 * d13 + c2 * c3 * d23) =
    -((d12 + d13 - d23) * (c1 * c1) +
      (d12 + d23 - d13) * (c2 * c2) +
      (d13 + d23 - d12) * (c3 * c3)) := by
  have hc3 : c3 = -(c1 + c2) := by omega
  subst hc3
  have h1 : (-(c1 + c2)) * (-(c1 + c2)) = c1 * c1 + 2 * (c1 * c2) + c2 * c2 := by
    rw [Int.neg_mul_neg, Int.add_mul, Int.mul_add, Int.mul_add]
    have h21 : c2 * c1 = c1 * c2 := Int.mul_comm c2 c1
    rw [h21]
    omega
  have h2 : c1 * (-(c1 + c2)) = -(c1 * c1 + c1 * c2) := by
    rw [Int.mul_neg, Int.mul_add]
  have h3 : c2 * (-(c1 + c2)) = -(c1 * c2 + c2 * c2) := by
    rw [Int.mul_neg, Int.mul_add, Int.mul_comm c2 c1]
  rw [h1, h2, h3]
  have e1 : (d12 + d13 - d23) * (c1 * c1) =
      d12 * (c1 * c1) + d13 * (c1 * c1) - d23 * (c1 * c1) := by
    rw [Int.sub_mul, Int.add_mul]
  have e2 : (d12 + d23 - d13) * (c2 * c2) =
      d12 * (c2 * c2) + d23 * (c2 * c2) - d13 * (c2 * c2) := by
    rw [Int.sub_mul, Int.add_mul]
  have e3 : (d13 + d23 - d12) * (c1 * c1 + 2 * (c1 * c2) + c2 * c2) =
      (d13 + d23 - d12) * (c1 * c1) + 2 * ((d13 + d23 - d12) * (c1 * c2)) +
      (d13 + d23 - d12) * (c2 * c2) := by
    rw [Int.mul_add, Int.mul_add]
    have hm : (d13 + d23 - d12) * (2 * (c1 * c2)) = 2 * ((d13 + d23 - d12) * (c1 * c2)) := by
      rw [← Int.mul_assoc, Int.mul_comm (d13 + d23 - d12) 2, Int.mul_assoc]
    rw [hm]
  have e4 : (d13 + d23 - d12) * (c1 * c1) =
      d13 * (c1 * c1) + d23 * (c1 * c1) - d12 * (c1 * c1) := by
    rw [Int.sub_mul, Int.add_mul]
  have e5 : (d13 + d23 - d12) * (c1 * c2) =
      d13 * (c1 * c2) + d23 * (c1 * c2) - d12 * (c1 * c2) := by
    rw [Int.sub_mul, Int.add_mul]
  have e6 : (d13 + d23 - d12) * (c2 * c2) =
      d13 * (c2 * c2) + d23 * (c2 * c2) - d12 * (c2 * c2) := by
    rw [Int.sub_mul, Int.add_mul]
  have l1 : c1 * c2 * d12 = d12 * (c1 * c2) := Int.mul_comm _ _
  have l2 : -(c1 * c1 + c1 * c2) * d13 = -(d13 * (c1 * c1) + d13 * (c1 * c2)) := by
    rw [Int.neg_mul, Int.mul_comm, Int.mul_add]
  have l3 : -(c1 * c2 + c2 * c2) * d23 = -(d23 * (c1 * c2) + d23 * (c2 * c2)) := by
    rw [Int.neg_mul, Int.mul_comm, Int.mul_add]
  rw [e1, e2, e3, e4, e5, e6, l1, l2, l3]
  omega

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  if h : 0 ≤ x then
    exact Int.mul_nonneg h h
  else
    have hn : 0 ≤ -x := by omega
    have hp := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hp
    exact hp

theorem three_point_metric_cnd (d12 d13 d23 c1 c2 c3 : Int)
    (hsum : c1 + c2 + c3 = 0)
    (ht1 : d23 ≤ d12 + d13) (ht2 : d13 ≤ d12 + d23) (ht3 : d12 ≤ d13 + d23) :
    2 * (c1 * c2 * d12 + c1 * c3 * d13 + c2 * c3 * d23) ≤ 0 := by
  rw [three_point_metric_cnd_sos d12 d13 d23 c1 c2 c3 hsum]
  have h1 : 0 ≤ (d12 + d13 - d23) * (c1 * c1) :=
    Int.mul_nonneg (by omega) (sq_nonneg c1)
  have h2 : 0 ≤ (d12 + d23 - d13) * (c2 * c2) :=
    Int.mul_nonneg (by omega) (sq_nonneg c2)
  have h3 : 0 ≤ (d13 + d23 - d12) * (c3 * c3) :=
    Int.mul_nonneg (by omega) (sq_nonneg c3)
  omega

/-- Helper: Heron discriminant identity
    `4 * a^2 * b^2 - (a^2 + b^2 - c^2)^2 = (a + b + c) * (a + b - c) * (a + c - b) * (b + c - a)`. -/
private theorem heron_identity (a b c : Int) :
    4 * (a * a) * (b * b) - (a * a + b * b - c * c) * (a * a + b * b - c * c) =
    (a + b + c) * (a + b - c) * (a + c - b) * (b + c - a) := by
  have dsq : ∀ u v : Int, (u + v) * (u - v) = u * u - v * v := by
    intro u v
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]
    omega
  have hL : 4 * (a * a) * (b * b) - (a * a + b * b - c * c) * (a * a + b * b - c * c) =
      (2 * a * b + (a * a + b * b - c * c)) * (2 * a * b - (a * a + b * b - c * c)) := by
    have h4 : (2 * a * b) * (2 * a * b) = 4 * (a * a) * (b * b) := by
      calc (2 * a * b) * (2 * a * b)
          = ((2 * a) * (2 * a)) * (b * b) := by
            rw [Int.mul_assoc, ← Int.mul_assoc b (2 * a) b, Int.mul_comm b (2 * a),
                Int.mul_assoc (2 * a) b b, ← Int.mul_assoc]
        _ = (4 * (a * a)) * (b * b) := by
            have ha : (2 * a) * (2 * a) = 4 * (a * a) := by
              rw [Int.mul_assoc, ← Int.mul_assoc a 2 a, Int.mul_comm a 2,
                  Int.mul_assoc 2 a a, ← Int.mul_assoc]
              rfl
            rw [ha]
    rw [← h4, dsq]
  have hf1 : 2 * a * b + (a * a + b * b - c * c) = (a + b + c) * (a + b - c) := by
    rw [dsq (a + b) c, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]
    have h2ab : 2 * a * b = a * b + a * b := by
      rw [Int.mul_assoc]
      omega
    omega
  have hf2 : 2 * a * b - (a * a + b * b - c * c) = (a + c - b) * (b + c - a) := by
    have hcab : (c + (a - b)) * (c - (a - b)) = c * c - (a - b) * (a - b) := dsq c (a - b)
    have h1 : c + (a - b) = a + c - b := by omega
    have h2 : c - (a - b) = b + c - a := by omega
    rw [h1, h2] at hcab
    rw [hcab, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
    have h2ab : 2 * a * b = a * b + a * b := by
      rw [Int.mul_assoc]
      omega
    omega
  rw [hL, hf1, hf2, ← Int.mul_assoc]

/-- **Theorem 2 (Universal 3-Point CND for `d^2`, Scaled Heron-SOS Proof):**
    For any 3-point metric space `(d12, d13, d23)` with nonnegative distances satisfying
    the triangle inequalities and any zero-sum weights `c1 + c2 + c3 = 0`,
    `2 * (c1 * c2 * d12^2 + c1 * c3 * d13^2 + c2 * c3 * d23^2) ≤ 0`.
    This explains why `n = 4` is the exact minimum size where `d^2` can fail CND. -/
theorem three_point_squared_metric_cnd (d12 d13 d23 c1 c2 c3 : Int)
    (hsum : c1 + c2 + c3 = 0)
    (_hd12 : 0 ≤ d12) (hd13 : 0 ≤ d13) (hd23 : 0 ≤ d23)
    (ht1 : d23 ≤ d12 + d13) (ht2 : d13 ≤ d12 + d23) (ht3 : d12 ≤ d13 + d23) :
    2 * (c1 * c2 * (d12 * d12) + c1 * c3 * (d13 * d13) + c2 * c3 * (d23 * d23)) ≤ 0 := by
  have hc3 : c3 = -(c1 + c2) := by omega
  subst hc3
  let A := d13 * d13
  let B := d13 * d13 + d23 * d23 - d12 * d12
  let C := d23 * d23
  have hquad :
      2 * (c1 * c2 * (d12 * d12) + c1 * -(c1 + c2) * (d13 * d13) +
           c2 * -(c1 + c2) * (d23 * d23)) =
      -(2 * (A * (c1 * c1) + B * (c1 * c2) + C * (c2 * c2))) := by
    have h1 : c1 * -(c1 + c2) * (d13 * d13) = -(A * (c1 * c1) + A * (c1 * c2)) := by
      rw [Int.mul_neg, Int.neg_mul, Int.mul_comm (c1 * (c1 + c2)) A, Int.mul_add, Int.mul_add]
    have h2 : c2 * -(c1 + c2) * (d23 * d23) = -(C * (c1 * c2) + C * (c2 * c2)) := by
      rw [Int.mul_neg, Int.neg_mul, Int.mul_comm (c2 * (c1 + c2)) C, Int.mul_add,
          Int.mul_comm c2 c1, Int.mul_add]
    have h3 : c1 * c2 * (d12 * d12) = (d12 * d12) * (c1 * c2) := Int.mul_comm _ _
    have hB : B * (c1 * c2) = A * (c1 * c2) + C * (c1 * c2) - (d12 * d12) * (c1 * c2) := by
      dsimp only [A, B, C]
      rw [Int.sub_mul, Int.add_mul]
    rw [h1, h2, h3, hB]
    omega
  rw [hquad]
  have hnonneg : 0 ≤ A * (c1 * c1) + B * (c1 * c2) + C * (c2 * c2) := by
    by_cases hA0 : d13 = 0
    · have heq : d12 = d23 := by omega
      dsimp only [A, B, C]
      rw [hA0, heq]
      have hC : 0 ≤ d23 * d23 * (c2 * c2) :=
        Int.mul_nonneg (sq_nonneg d23) (sq_nonneg c2)
      omega
    · have hApos : 0 < 4 * A := by
        have hd13_pos : 0 < d13 := by omega
        have hsq : 0 < d13 * d13 := Int.mul_pos hd13_pos hd13_pos
        dsimp only [A]
        omega
      have hscale :
          4 * A * (A * (c1 * c1) + B * (c1 * c2) + C * (c2 * c2)) =
          (2 * A * c1 + B * c2) * (2 * A * c1 + B * c2) +
          (4 * A * C - B * B) * (c2 * c2) := by
        have hsq : (2 * A * c1 + B * c2) * (2 * A * c1 + B * c2) =
            4 * A * (A * (c1 * c1)) + 4 * A * (B * (c1 * c2)) + B * B * (c2 * c2) := by
          rw [Int.add_mul, Int.mul_add, Int.mul_add]
          have t1 : (2 * A * c1) * (2 * A * c1) = 4 * A * (A * (c1 * c1)) := by
            calc (2 * A * c1) * (2 * A * c1)
                = ((2 * A) * (2 * A)) * (c1 * c1) := by
                  rw [Int.mul_assoc, ← Int.mul_assoc c1 (2 * A) c1, Int.mul_comm c1 (2 * A),
                      Int.mul_assoc (2 * A) c1 c1, ← Int.mul_assoc]
              _ = (4 * (A * A)) * (c1 * c1) := by
                  have h4 : (2 * A) * (2 * A) = 4 * (A * A) := by
                    rw [Int.mul_assoc, ← Int.mul_assoc A 2 A, Int.mul_comm A 2,
                        Int.mul_assoc 2 A A, ← Int.mul_assoc]
                    rfl
                  rw [h4]
              _ = 4 * A * (A * (c1 * c1)) := by
                  rw [← Int.mul_assoc 4 A A, Int.mul_assoc (4 * A) A (c1 * c1)]
          have t2 : (B * c2) * (2 * A * c1) = (2 * A * c1) * (B * c2) := Int.mul_comm _ _
          have t3 : (2 * A * c1) * (B * c2) + (2 * A * c1) * (B * c2) = 4 * A * (B * (c1 * c2)) := by
            have hmid : (2 * A * c1) * (B * c2) = 2 * A * (B * (c1 * c2)) := by
              rw [Int.mul_assoc (2 * A) c1 (B * c2), ← Int.mul_assoc c1 B c2,
                  Int.mul_comm c1 B, Int.mul_assoc B c1 c2]
            rw [hmid]
            have h24 : 2 * A * (B * (c1 * c2)) + 2 * A * (B * (c1 * c2)) =
                (2 * A + 2 * A) * (B * (c1 * c2)) := (Int.add_mul _ _ _).symm
            rw [h24]
            have h4a : 2 * A + 2 * A = 4 * A := by omega
            rw [h4a]
          have t4 : (B * c2) * (B * c2) = B * B * (c2 * c2) := by
            rw [Int.mul_assoc, ← Int.mul_assoc c2 B c2, Int.mul_comm c2 B,
                Int.mul_assoc B c2 c2, ← Int.mul_assoc]
          rw [t1, t2, t4]
          omega
        have hsub : (4 * A * C - B * B) * (c2 * c2) =
            4 * A * (C * (c2 * c2)) - B * B * (c2 * c2) := by
          rw [Int.sub_mul, Int.mul_assoc (4 * A) C (c2 * c2)]
        rw [Int.mul_add, Int.mul_add, hsq, hsub]
        omega
      have hheron : 0 ≤ 4 * A * C - B * B := by
        dsimp only [A, B, C]
        rw [heron_identity d13 d23 d12]
        have f1 : 0 ≤ d13 + d23 + d12 := by omega
        have f2 : 0 ≤ d13 + d23 - d12 := by omega
        have f3 : 0 ≤ d13 + d12 - d23 := by omega
        have f4 : 0 ≤ d23 + d12 - d13 := by omega
        exact Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg f1 f2) f3) f4
      have hprod_nn : 0 ≤ 4 * A * (A * (c1 * c1) + B * (c1 * c2) + C * (c2 * c2)) := by
        rw [hscale]
        exact Int.add_nonneg (sq_nonneg _)
          (Int.mul_nonneg hheron (sq_nonneg c2))
      by_cases hlt : A * (c1 * c1) + B * (c1 * c2) + C * (c2 * c2) < 0
      · have hneg := Int.mul_pos hApos (by omega : 0 < -(A * (c1 * c1) + B * (c1 * c2) + C * (c2 * c2)))
        rw [Int.mul_neg] at hneg
        omega
      · omega
  omega

/-- 4-point star `K_{1,3}` metric: center `0`, leaves `1, 2, 3`, edge length `1`. -/
def starDist : Fin 4 → Fin 4 → Int
  | ⟨0, _⟩, ⟨0, _⟩ => 0
  | ⟨0, _⟩, ⟨_, _⟩ => 1
  | ⟨_, _⟩, ⟨0, _⟩ => 1
  | ⟨i, _⟩, ⟨j, _⟩ => if i == j then 0 else 2

/-- Zero-sum witness weights `(-3, 1, 1, 1)` on `K_{1,3}`. -/
def starWeight : Fin 4 → Int
  | ⟨0, _⟩ => -3
  | ⟨_, _⟩ => 1

/-- **Theorem 3 (Sharp 4-Point Counterexample on Star `K_{1,3}`):**
    With zero-sum weights `c = (-3, 1, 1, 1)` on the 4-point tree metric `K_{1,3}`,
    `∑_{i,j} c_i c_j d(i,j)^2 = +6 > 0` (proving `d^2` fails CND at `n = 4`),
    while `∑_{i,j} c_i c_j d(i,j) = -6 < 0` (`d` remains CND). -/
theorem four_point_star_counterexample :
    (starWeight 0 + starWeight 1 + starWeight 2 + starWeight 3 = 0) ∧
    (let quad (f : Int → Int) : Int :=
       let pts : List (Fin 4) := [0, 1, 2, 3]
       pts.foldl (fun acc i =>
         pts.foldl (fun acc2 j => acc2 + starWeight i * starWeight j * f (starDist i j)) acc) 0
     quad (fun x => x * x) = 6 ∧ quad (fun x => x) = -6) := by
  decide

#print axioms three_point_metric_cnd_sos
#print axioms three_point_metric_cnd
#print axioms three_point_squared_metric_cnd
#print axioms four_point_star_counterexample

end GeodesicMaternCND
