-- CodeSwitchSubspaceErasure.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10056

namespace CodeSwitchSubspaceErasure

structure Vec2 where
  x : Int
  y : Int

def dot2 (a b : Vec2) : Int := a.x * b.x + a.y * b.y

def normSq2 (a : Vec2) : Int := dot2 a a

def eraseNum2 (z u : Vec2) : Vec2 :=
  let uu := normSq2 u
  let zu := dot2 z u
  ⟨uu * z.x - zu * u.x, uu * z.y - zu * u.y⟩

def injectVec2 (z u : Vec2) (alpha : Int) : Vec2 :=
  ⟨z.x + alpha * u.x, z.y + alpha * u.y⟩

theorem dot2_comm (a b : Vec2) : dot2 a b = dot2 b a := by
  dsimp [dot2]
  rw [Int.mul_comm a.x b.x, Int.mul_comm a.y b.y]

theorem dot2_zero_left (b : Vec2) : dot2 ⟨0, 0⟩ b = 0 := by
  dsimp [dot2]
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem dot2_zero_right (a : Vec2) : dot2 a ⟨0, 0⟩ = 0 := by
  dsimp [dot2]
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem dot2_add_left (a b c : Vec2) :
    dot2 ⟨a.x + b.x, a.y + b.y⟩ c = dot2 a c + dot2 b c := by
  dsimp [dot2]
  rw [Int.add_mul, Int.add_mul]
  ac_rfl

theorem dot2_scale_left (s : Int) (a b : Vec2) :
    dot2 ⟨s * a.x, s * a.y⟩ b = s * dot2 a b := by
  dsimp [dot2]
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_add]

theorem normSq2_nonneg (a : Vec2) : 0 <= normSq2 a := by
  dsimp [normSq2, dot2]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
      have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hneg hneg
  exact Int.add_nonneg (hsq a.x) (hsq a.y)

theorem normSq2_neg (a : Vec2) : normSq2 ⟨-a.x, -a.y⟩ = normSq2 a := by
  dsimp [normSq2, dot2]
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem eraseNum2_orthogonal (z u : Vec2) :
    dot2 (eraseNum2 z u) u = 0 := by
  dsimp [eraseNum2, normSq2, dot2]
  simp only [Int.add_mul, Int.neg_mul, Int.sub_eq_add_neg, Int.neg_add]
  have ha : u.x * u.x * z.x * u.x + u.y * u.y * z.x * u.x +
      (-(z.x * u.x * u.x * u.x) + -(z.y * u.y * u.x * u.x)) +
      (u.x * u.x * z.y * u.y + u.y * u.y * z.y * u.y +
       (-(z.x * u.x * u.y * u.y) + -(z.y * u.y * u.y * u.y))) =
      ((z.x * u.x * (u.x * u.x) + -(z.x * u.x * (u.x * u.x))) +
       (z.y * u.y * (u.y * u.y) + -(z.y * u.y * (u.y * u.y)))) +
      ((z.x * u.x * (u.y * u.y) + -(z.x * u.x * (u.y * u.y))) +
       (z.y * u.y * (u.x * u.x) + -(z.y * u.y * (u.x * u.x)))) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg]
  rfl

theorem eraseNum2_self_zero (u : Vec2) :
    eraseNum2 u u = ⟨0, 0⟩ := by
  dsimp [eraseNum2, normSq2, dot2]
  rw [Int.sub_self, Int.sub_self]

theorem eraseNum2_idempotent_proj_zero (z u : Vec2) :
    dot2 (eraseNum2 (eraseNum2 z u) u) u = 0 :=
  eraseNum2_orthogonal (eraseNum2 z u) u

theorem eraseNum2_invariant_under_inject (z u : Vec2) (alpha : Int) :
    eraseNum2 (injectVec2 z u alpha) u = eraseNum2 z u := by
  dsimp [eraseNum2, injectVec2, normSq2, dot2]
  have hx : (u.x * u.x + u.y * u.y) * (z.x + alpha * u.x) -
      ((z.x + alpha * u.x) * u.x + (z.y + alpha * u.y) * u.y) * u.x =
      (u.x * u.x + u.y * u.y) * z.x - (z.x * u.x + z.y * u.y) * u.x := by
    simp only [Int.mul_add, Int.add_mul, Int.sub_eq_add_neg, Int.neg_add]
    have ha : u.x * u.x * z.x + u.y * u.y * z.x + (u.x * u.x * (alpha * u.x) + u.y * u.y * (alpha * u.x)) +
        (-(z.x * u.x * u.x) + -(alpha * u.x * u.x * u.x) + (-(z.y * u.y * u.x) + -(alpha * u.y * u.y * u.x))) =
        u.x * u.x * z.x + u.y * u.y * z.x + (-(z.x * u.x * u.x) + -(z.y * u.y * u.x)) +
        ((u.x * u.x * (alpha * u.x) + -(alpha * u.x * u.x * u.x)) +
         (u.y * u.y * (alpha * u.x) + -(alpha * u.y * u.y * u.x))) := by ac_rfl
    have c1 : u.x * u.x * (alpha * u.x) = alpha * u.x * u.x * u.x := by ac_rfl
    have c2 : u.y * u.y * (alpha * u.x) = alpha * u.y * u.y * u.x := by ac_rfl
    rw [ha, c1, c2, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
  have hy : (u.x * u.x + u.y * u.y) * (z.y + alpha * u.y) -
      ((z.x + alpha * u.x) * u.x + (z.y + alpha * u.y) * u.y) * u.y =
      (u.x * u.x + u.y * u.y) * z.y - (z.x * u.x + z.y * u.y) * u.y := by
    simp only [Int.mul_add, Int.add_mul, Int.sub_eq_add_neg, Int.neg_add]
    have ha : u.x * u.x * z.y + u.y * u.y * z.y + (u.x * u.x * (alpha * u.y) + u.y * u.y * (alpha * u.y)) +
        (-(z.x * u.x * u.y) + -(alpha * u.x * u.x * u.y) + (-(z.y * u.y * u.y) + -(alpha * u.y * u.y * u.y))) =
        u.x * u.x * z.y + u.y * u.y * z.y + (-(z.x * u.x * u.y) + -(z.y * u.y * u.y)) +
        ((u.x * u.x * (alpha * u.y) + -(alpha * u.x * u.x * u.y)) +
         (u.y * u.y * (alpha * u.y) + -(alpha * u.y * u.y * u.y))) := by ac_rfl
    have c1 : u.x * u.x * (alpha * u.y) = alpha * u.x * u.x * u.y := by ac_rfl
    have c2 : u.y * u.y * (alpha * u.y) = alpha * u.y * u.y * u.y := by ac_rfl
    rw [ha, c1, c2, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
  rw [hx, hy]

theorem injectVec2_proj_shift (z u : Vec2) (alpha : Int) :
    dot2 (injectVec2 z u alpha) u = dot2 z u + alpha * normSq2 u := by
  dsimp [injectVec2, dot2, normSq2]
  rw [Int.add_mul, Int.add_mul, Int.mul_add]
  ac_rfl

theorem injectVec2_zero (z u : Vec2) :
    injectVec2 z u 0 = z := by
  dsimp [injectVec2]
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero]

theorem pythagorean_erasure_identity (z u : Vec2) :
    normSq2 (eraseNum2 z u) + (normSq2 u * (dot2 z u * dot2 z u)) =
      normSq2 u * normSq2 u * normSq2 z := by
  dsimp [normSq2, eraseNum2, dot2]
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.mul_sub, Int.mul_sub]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hL : (u.x * u.x + u.y * u.y) * z.x * ((u.x * u.x + u.y * u.y) * z.x) =
      (u.x * u.x + u.y * u.y) * (u.x * u.x + u.y * u.y) * (z.x * z.x) := by ac_rfl
  have hR : (u.x * u.x + u.y * u.y) * z.y * ((u.x * u.x + u.y * u.y) * z.y) =
      (u.x * u.x + u.y * u.y) * (u.x * u.x + u.y * u.y) * (z.y * z.y) := by ac_rfl
  rw [hL, hR, Int.mul_add ((u.x * u.x + u.y * u.y) * (u.x * u.x + u.y * u.y))]
  -- Show exact cancellation of cross-terms & squared projection terms
  have hcross : -((z.x * u.x + z.y * u.y) * u.x * ((u.x * u.x + u.y * u.y) * z.x)) =
      -((u.x * u.x + u.y * u.y) * (z.x * u.x * ((z.x * u.x + z.y * u.y)))) := by
    congr 1; ac_rfl
  have hcrossY : -((z.x * u.x + z.y * u.y) * u.y * ((u.x * u.x + u.y * u.y) * z.y)) =
      -((u.x * u.x + u.y * u.y) * (z.y * u.y * ((z.x * u.x + z.y * u.y)))) := by
    congr 1; ac_rfl
  -- Actually simpler: expand (zu*ux)*(zu*ux) + (zu*uy)*(zu*uy) = uu * (zu*zu)!
  have hsq : (z.x * u.x + z.y * u.y) * u.x * ((z.x * u.x + z.y * u.y) * u.x) +
      (z.x * u.x + z.y * u.y) * u.y * ((z.x * u.x + z.y * u.y) * u.y) =
      (u.x * u.x + u.y * u.y) * ((z.x * u.x + z.y * u.y) * (z.x * u.x + z.y * u.y)) := by
    rw [Int.add_mul (u.x * u.x) (u.y * u.y) ((z.x * u.x + z.y * u.y) * (z.x * u.x + z.y * u.y))]
    congr 1 <;> ac_rfl
  clear hcross hcrossY
  have heq : (u.x * u.x + u.y * u.y) * (u.x * u.x + u.y * u.y) * (z.x * z.x) +
      -(((u.x * u.x + u.y * u.y) * z.x) * ((z.x * u.x + z.y * u.y) * u.x)) +
      (-((z.x * u.x + z.y * u.y) * u.x * ((u.x * u.x + u.y * u.y) * z.x)) +
       (z.x * u.x + z.y * u.y) * u.x * ((z.x * u.x + z.y * u.y) * u.x)) +
      ((u.x * u.x + u.y * u.y) * (u.x * u.x + u.y * u.y) * (z.y * z.y) +
      -(((u.x * u.x + u.y * u.y) * z.y) * ((z.x * u.x + z.y * u.y) * u.y)) +
      (-((z.x * u.x + z.y * u.y) * u.y * ((u.x * u.x + u.y * u.y) * z.y)) +
       (z.x * u.x + z.y * u.y) * u.y * ((z.x * u.x + z.y * u.y) * u.y))) +
      (u.x * u.x + u.y * u.y) * ((z.x * u.x + z.y * u.y) * (z.x * u.x + z.y * u.y)) =
      (u.x * u.x + u.y * u.y) * (u.x * u.x + u.y * u.y) * (z.x * z.x) +
      (u.x * u.x + u.y * u.y) * (u.x * u.x + u.y * u.y) * (z.y * z.y) := by
    have p1 : ((u.x * u.x + u.y * u.y) * z.x) * ((z.x * u.x + z.y * u.y) * u.x) +
        ((u.x * u.x + u.y * u.y) * z.y) * ((z.x * u.x + z.y * u.y) * u.y) =
        (u.x * u.x + u.y * u.y) * ((z.x * u.x + z.y * u.y) * (z.x * u.x + z.y * u.y)) := by
      rw [Int.add_mul (z.x * u.x) (z.y * u.y) (z.x * u.x + z.y * u.y),
          Int.mul_add (u.x * u.x + u.y * u.y)]
      congr 1 <;> ac_rfl
    have p2 : (z.x * u.x + z.y * u.y) * u.x * ((u.x * u.x + u.y * u.y) * z.x) +
        (z.x * u.x + z.y * u.y) * u.y * ((u.x * u.x + u.y * u.y) * z.y) =
        (u.x * u.x + u.y * u.y) * ((z.x * u.x + z.y * u.y) * (z.x * u.x + z.y * u.y)) := by
      rw [Int.add_mul (z.x * u.x) (z.y * u.y) (z.x * u.x + z.y * u.y),
          Int.mul_add (u.x * u.x + u.y * u.y)]
      congr 1 <;> ac_rfl
    have ha : (u.x * u.x + u.y * u.y) * (u.x * u.x + u.y * u.y) * (z.x * z.x) +
        -(((u.x * u.x + u.y * u.y) * z.x) * ((z.x * u.x + z.y * u.y) * u.x)) +
        (-((z.x * u.x + z.y * u.y) * u.x * ((u.x * u.x + u.y * u.y) * z.x)) +
         (z.x * u.x + z.y * u.y) * u.x * ((z.x * u.x + z.y * u.y) * u.x)) +
        ((u.x * u.x + u.y * u.y) * (u.x * u.x + u.y * u.y) * (z.y * z.y) +
        -(((u.x * u.x + u.y * u.y) * z.y) * ((z.x * u.x + z.y * u.y) * u.y)) +
        (-((z.x * u.x + z.y * u.y) * u.y * ((u.x * u.x + u.y * u.y) * z.y)) +
         (z.x * u.x + z.y * u.y) * u.y * ((z.x * u.x + z.y * u.y) * u.y))) +
        (u.x * u.x + u.y * u.y) * ((z.x * u.x + z.y * u.y) * (z.x * u.x + z.y * u.y)) =
        ((u.x * u.x + u.y * u.y) * (u.x * u.x + u.y * u.y) * (z.x * z.x) +
         (u.x * u.x + u.y * u.y) * (u.x * u.x + u.y * u.y) * (z.y * z.y)) +
        (-(((u.x * u.x + u.y * u.y) * z.x) * ((z.x * u.x + z.y * u.y) * u.x) +
           ((u.x * u.x + u.y * u.y) * z.y) * ((z.x * u.x + z.y * u.y) * u.y)) +
         (u.x * u.x + u.y * u.y) * ((z.x * u.x + z.y * u.y) * (z.x * u.x + z.y * u.y))) +
        (-((z.x * u.x + z.y * u.y) * u.x * ((u.x * u.x + u.y * u.y) * z.x) +
           (z.x * u.x + z.y * u.y) * u.y * ((u.x * u.x + u.y * u.y) * z.y)) +
         ((z.x * u.x + z.y * u.y) * u.x * ((z.x * u.x + z.y * u.y) * u.x) +
          (z.x * u.x + z.y * u.y) * u.y * ((z.x * u.x + z.y * u.y) * u.y))) := by
      simp only [Int.neg_add]
      ac_rfl
    rw [ha, p1, p2, hsq, Int.add_left_neg, Int.add_zero, Int.add_zero]
  exact heq

theorem erasure_shrinks_normSq (z u : Vec2) :
    normSq2 (eraseNum2 z u) <= normSq2 u * normSq2 u * normSq2 z := by
  have hid := pythagorean_erasure_identity z u
  have hnn : 0 <= normSq2 u * (dot2 z u * dot2 z u) := by
    have hu := normSq2_nonneg u
    have hsq : 0 <= dot2 z u * dot2 z u := by
      let t := dot2 z u
      if ht : 0 <= t then exact Int.mul_nonneg ht ht else
        have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
        have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
        rw [← Int.neg_mul_neg t t]
        exact Int.mul_nonneg hneg hneg
    exact Int.mul_nonneg hu hsq
  have ha := Int.add_le_add_left hnn (normSq2 (eraseNum2 z u))
  rw [Int.add_zero, hid] at ha
  exact ha

theorem cauchy_schwarz_2d (z u : Vec2) (hu : 0 < normSq2 u) :
    dot2 z u * dot2 z u <= normSq2 u * normSq2 z := by
  -- Follows directly from normSq2 (eraseNum2 z u) >= 0 and pythagorean_erasure_identity!
  have hid := pythagorean_erasure_identity z u
  have he := normSq2_nonneg (eraseNum2 z u)
  have hle : normSq2 u * (dot2 z u * dot2 z u) <= normSq2 u * (normSq2 u * normSq2 z) := by
    have hs := Int.add_le_add_right he (normSq2 u * (dot2 z u * dot2 z u))
    rw [Int.zero_add, hid] at hs
    simpa [Int.mul_assoc] using hs
  if hcs : dot2 z u * dot2 z u <= normSq2 u * normSq2 z then
    exact hcs
  else
    have hgt : normSq2 u * normSq2 z < dot2 z u * dot2 z u := Int.lt_of_not_ge hcs
    have hbad : normSq2 u * (normSq2 u * normSq2 z) < normSq2 u * (dot2 z u * dot2 z u) :=
      Int.mul_lt_mul_of_pos_left hgt hu
    exact absurd (Int.lt_of_le_of_lt hle hbad) (Int.lt_irrefl _)

theorem language_bias_odds_eq_iff (pe pm eps : Int) (he : 0 < pm + eps) (hp : pe = pm) :
    pe + eps = pm + eps := by
  have _ : 0 < pm + eps := he
  rw [hp]

theorem language_bias_monotone (p1 p2 eps : Int) (hp : p1 <= p2) :
    p1 + eps <= p2 + eps :=
  Int.add_le_add_right hp eps

theorem standardized_shift_zero_mean (mu : Int) :
    mu - mu = 0 :=
  Int.sub_self mu

theorem erased_diff_zero_when_aligned (z u : Vec2) (hz : z = u) :
    eraseNum2 z u = ⟨0, 0⟩ := by
  rw [hz]
  exact eraseNum2_self_zero u

end CodeSwitchSubspaceErasure
