/-
  arXiv:2612.10827 — Weighted Bipartite Rubric Alignment & Symmetric Mirror Score Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BipartiteRubricAlignment

def pairScore2 (w1 u1 s1 w2 u2 s2 : Int) : Int := (w1 + u1) * s1 + (w2 + u2) * s2

def weightCap2 (w1 u1 w2 u2 : Int) : Int := (w1 + u1) + (w2 + u2)

def mirrorMax (a b : Int) : Int := if _ : a <= b then b else a

def routeCombo3 (r d b : Int) : Int := 11 * r + 5 * d + 4 * b

theorem mirrorMax_comm (a b : Int) : mirrorMax a b = mirrorMax b a := by
  unfold mirrorMax
  match (inferInstance : Decidable (a <= b)) with
  | isTrue hab =>
    rw [dite_eq_left hab]
    match (inferInstance : Decidable (b <= a)) with
    | isTrue hba => rw [dite_eq_left hba]; exact Int.le_antisymm hba hab
    | isFalse hba => rw [dite_eq_right hba]
  | isFalse hab =>
    rw [dite_eq_right hab]
    match (inferInstance : Decidable (b <= a)) with
    | isTrue hba => rw [dite_eq_left hba]
    | isFalse hba =>
      rw [dite_eq_right hba]
      match Int.le_total a b with
      | Or.inl h => exact False.elim (hab h)
      | Or.inr h => exact False.elim (hba h)

theorem mirrorMax_ge_left (a b : Int) : a <= mirrorMax a b := by
  unfold mirrorMax
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl a

theorem mirrorMax_ge_right (a b : Int) : b <= mirrorMax a b := by
  rw [mirrorMax_comm]
  exact mirrorMax_ge_left b a

theorem mirrorMax_idem (a : Int) : mirrorMax a a = a := by
  unfold mirrorMax
  rw [dite_eq_left (Int.le_refl a)]

theorem mirrorMax_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    mirrorMax a1 b1 <= mirrorMax a2 b2 := by
  unfold mirrorMax
  match (inferInstance : Decidable (a1 <= b1)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_trans hb (mirrorMax_ge_right a2 b2)
  | isFalse h => rw [dite_eq_right h]; exact Int.le_trans ha (mirrorMax_ge_left a2 b2)

theorem pairScore2_le_weightCap {w1 u1 s1 w2 u2 s2 top : Int}
    (hw1 : 0 <= w1 + u1) (hw2 : 0 <= w2 + u2) (hs1 : s1 <= top) (hs2 : s2 <= top) :
    pairScore2 w1 u1 s1 w2 u2 s2 <= weightCap2 w1 u1 w2 u2 * top := by
  unfold pairScore2 weightCap2
  rw [Int.add_mul (w1 + u1) (w2 + u2) top]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hs1 hw1) (Int.mul_le_mul_of_nonneg_left hs2 hw2)

theorem pairScore2_nonneg {w1 u1 s1 w2 u2 s2 : Int}
    (hw1 : 0 <= w1 + u1) (hw2 : 0 <= w2 + u2) (hs1 : 0 <= s1) (hs2 : 0 <= s2) :
    0 <= pairScore2 w1 u1 s1 w2 u2 s2 :=
  Int.add_nonneg (Int.mul_nonneg hw1 hs1) (Int.mul_nonneg hw2 hs2)

theorem pairScore2_perfect_unit (w1 u1 w2 u2 : Int) :
    pairScore2 w1 u1 1 w2 u2 1 = weightCap2 w1 u1 w2 u2 := by
  unfold pairScore2 weightCap2
  rw [Int.mul_one, Int.mul_one]

theorem pairScore2_zero_sim (w1 u1 w2 u2 : Int) : pairScore2 w1 u1 0 w2 u2 0 = 0 := by
  unfold pairScore2
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem pairScore2_comm (w1 u1 s1 w2 u2 s2 : Int) :
    pairScore2 w1 u1 s1 w2 u2 s2 = pairScore2 w2 u2 s2 w1 u1 s1 :=
  Int.add_comm ((w1 + u1) * s1) ((w2 + u2) * s2)

theorem pairScore2_mono_sim {w1 u1 a1 a2 w2 u2 b1 b2 : Int}
    (hw1 : 0 <= w1 + u1) (hw2 : 0 <= w2 + u2) (ha : a1 <= a2) (hb : b1 <= b2) :
    pairScore2 w1 u1 a1 w2 u2 b1 <= pairScore2 w1 u1 a2 w2 u2 b2 :=
  Int.add_le_add (Int.mul_le_mul_of_nonneg_left ha hw1) (Int.mul_le_mul_of_nonneg_left hb hw2)

theorem weightCap2_nonneg {w1 u1 w2 u2 : Int}
    (h1 : 0 <= w1) (h2 : 0 <= u1) (h3 : 0 <= w2) (h4 : 0 <= u2) :
    0 <= weightCap2 w1 u1 w2 u2 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) (Int.add_nonneg h3 h4)

theorem weightCap2_comm_mid (w1 u1 w2 u2 : Int) :
    weightCap2 w1 u1 w2 u2 = (w1 + w2) + (u1 + u2) := by
  unfold weightCap2
  rw [Int.add_assoc w1 u1 (w2 + u2), Int.add_comm u1 (w2 + u2), Int.add_assoc w2 u2 u1]
  rw [Int.add_comm u2 u1, <- Int.add_assoc w1 w2 (u1 + u2)]

theorem routeCombo3_const (c : Int) : routeCombo3 c c c = 20 * c := by
  unfold routeCombo3
  rw [<- Int.add_mul 11 5 c, <- Int.add_mul (11 + 5) 4 c]
  rfl

theorem routeCombo3_nonneg {r d b : Int} (hr : 0 <= r) (hd : 0 <= d) (hb : 0 <= b) :
    0 <= routeCombo3 r d b :=
  Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 11) hr) (Int.mul_nonneg (by decide : (0 : Int) <= 5) hd)) (Int.mul_nonneg (by decide : (0 : Int) <= 4) hb)

theorem routeCombo3_ge_min {lo r d b : Int} (hr : lo <= r) (hd : lo <= d) (hb : lo <= b) :
    20 * lo <= routeCombo3 r d b := by
  rw [<- routeCombo3_const lo]
  unfold routeCombo3
  exact Int.add_le_add (Int.add_le_add (Int.mul_le_mul_of_nonneg_left hr (by decide : (0 : Int) <= 11)) (Int.mul_le_mul_of_nonneg_left hd (by decide : (0 : Int) <= 5))) (Int.mul_le_mul_of_nonneg_left hb (by decide : (0 : Int) <= 4))

theorem routeCombo3_le_max {hi r d b : Int} (hr : r <= hi) (hd : d <= hi) (hb : b <= hi) :
    routeCombo3 r d b <= 20 * hi := by
  rw [<- routeCombo3_const hi]
  unfold routeCombo3
  exact Int.add_le_add (Int.add_le_add (Int.mul_le_mul_of_nonneg_left hr (by decide : (0 : Int) <= 11)) (Int.mul_le_mul_of_nonneg_left hd (by decide : (0 : Int) <= 5))) (Int.mul_le_mul_of_nonneg_left hb (by decide : (0 : Int) <= 4))

theorem routeCombo3_mono {r1 r2 d1 d2 b1 b2 : Int} (hr : r1 <= r2) (hd : d1 <= d2) (hb : b1 <= b2) :
    routeCombo3 r1 d1 b1 <= routeCombo3 r2 d2 b2 :=
  Int.add_le_add (Int.add_le_add (Int.mul_le_mul_of_nonneg_left hr (by decide : (0 : Int) <= 11)) (Int.mul_le_mul_of_nonneg_left hd (by decide : (0 : Int) <= 5))) (Int.mul_le_mul_of_nonneg_left hb (by decide : (0 : Int) <= 4))

theorem routeCombo3_scale (k r d b : Int) :
    routeCombo3 (k * r) (k * d) (k * b) = k * routeCombo3 r d b := by
  unfold routeCombo3
  have hf : forall c x : Int, c * (k * x) = k * (c * x) := by
    intro c x
    rw [<- Int.mul_assoc c k x, Int.mul_comm c k, Int.mul_assoc k c x]
  rw [hf 11 r, hf 5 d, hf 4 b, <- Int.mul_add k (11 * r) (5 * d), <- Int.mul_add k (11 * r + 5 * d) (4 * b)]

theorem pairScore2_scale_weights (k w1 u1 s1 w2 u2 s2 : Int) :
    pairScore2 (k * w1) (k * u1) s1 (k * w2) (k * u2) s2 = k * pairScore2 w1 u1 s1 w2 u2 s2 := by
  unfold pairScore2
  rw [<- Int.mul_add k w1 u1, <- Int.mul_add k w2 u2]
  rw [Int.mul_assoc k (w1 + u1) s1, Int.mul_assoc k (w2 + u2) s2, <- Int.mul_add k]

end BipartiteRubricAlignment
