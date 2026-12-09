/-
  arXiv:2612.10855 — Hernquist Wormhole Enclosed-Mass Enclosure & Epicyclic Positivity
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace HernquistWormholeEpicyclic

def hernquistDenom (a r : Int) : Int := (a + r) * (a + r)

def enclosedMassNum (r : Int) : Int := r * r

def massGap (a r : Int) : Int := hernquistDenom a r - enclosedMassNum r

def epicyclicSq (kRad kPhi : Int) : Int := kRad + kPhi

theorem wh_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem hernquistDenom_nonneg (a r : Int) : 0 <= hernquistDenom a r :=
  wh_sq_nonneg (a + r)

theorem hernquistDenom_pos {a r : Int} (ha : 0 < a) (hr : 0 <= r) : 0 < hernquistDenom a r := by
  have har : 0 < a + r :=
    Int.lt_of_lt_of_le ha (by have h := Int.add_le_add_left hr a; rw [Int.add_zero] at h; exact h)
  exact Int.mul_pos har har

theorem hernquistDenom_zero_r (a : Int) : hernquistDenom a 0 = a * a := by
  unfold hernquistDenom
  rw [Int.add_zero]

theorem hernquistDenom_mono_r {a r1 r2 : Int} (ha : 0 <= a) (hr1 : 0 <= r1) (hrr : r1 <= r2) :
    hernquistDenom a r1 <= hernquistDenom a r2 := by
  unfold hernquistDenom
  have h1 : a + r1 <= a + r2 := Int.add_le_add_left hrr a
  have h01 : 0 <= a + r1 := Int.add_nonneg ha hr1
  have h02 : 0 <= a + r2 := Int.le_trans h01 h1
  exact Int.mul_le_mul h1 h1 h01 h02

theorem hernquistDenom_scale (k a r : Int) :
    hernquistDenom (k * a) (k * r) = k * k * hernquistDenom a r := by
  unfold hernquistDenom
  rw [<- Int.mul_add k a r]
  rw [Int.mul_assoc k (a + r) (k * (a + r)), Int.mul_comm (a + r) (k * (a + r))]
  rw [Int.mul_assoc k (a + r) (a + r), <- Int.mul_assoc k k ((a + r) * (a + r))]

theorem enclosedMassNum_nonneg (r : Int) : 0 <= enclosedMassNum r := wh_sq_nonneg r

theorem enclosedMassNum_zero : enclosedMassNum 0 = 0 := rfl

theorem enclosedMassNum_even (r : Int) : enclosedMassNum (-r) = enclosedMassNum r :=
  Int.neg_mul_neg r r

theorem enclosedMassNum_mono {r1 r2 : Int} (h1 : 0 <= r1) (h12 : r1 <= r2) :
    enclosedMassNum r1 <= enclosedMassNum r2 :=
  Int.mul_le_mul h12 h12 h1 (Int.le_trans h1 h12)

theorem massGap_expand (a r : Int) : massGap a r = a * a + 2 * (a * r) := by
  unfold massGap hernquistDenom enclosedMassNum
  rw [Int.add_mul a r (a + r), Int.mul_add a a r, Int.mul_add r a r, Int.mul_comm r a]
  rw [Int.add_assoc (a * a) (a * r) (a * r + r * r), <- Int.add_assoc (a * r) (a * r) (r * r)]
  rw [<- Int.two_mul (a * r), <- Int.add_assoc (a * a) (2 * (a * r)) (r * r)]
  rw [Int.add_sub_cancel]

theorem massGap_nonneg {a r : Int} (ha : 0 <= a) (hr : 0 <= r) : 0 <= massGap a r := by
  rw [massGap_expand]
  exact Int.add_nonneg (wh_sq_nonneg a) (Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.mul_nonneg ha hr))

theorem massGap_pos {a r : Int} (ha : 0 < a) (hr : 0 <= r) : 0 < massGap a r := by
  rw [massGap_expand]
  have h1 : 0 < a * a := Int.mul_pos ha ha
  have h2 : 0 <= 2 * (a * r) := Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.mul_nonneg (Int.le_of_lt ha) hr)
  exact Int.lt_of_lt_of_le h1 (by have h := Int.add_le_add_left h2 (a * a); rw [Int.add_zero] at h; exact h)

theorem enclosedMass_le_asymp {a r : Int} (ha : 0 <= a) (hr : 0 <= r) :
    enclosedMassNum r <= hernquistDenom a r :=
  Int.le_of_sub_nonneg (massGap_nonneg ha hr)

theorem enclosedMass_ratio_mono {a r1 r2 : Int} (ha : 0 <= a) (hr1 : 0 <= r1) (hrr : r1 <= r2) :
    enclosedMassNum r1 * hernquistDenom a r2 <= enclosedMassNum r2 * hernquistDenom a r1 := by
  unfold enclosedMassNum hernquistDenom
  have hsq : forall x y : Int, (x * x) * (y * y) = (x * y) * (x * y) := by
    intro x y
    rw [Int.mul_assoc x x (y * y), Int.mul_comm x (y * y), Int.mul_assoc y y x, Int.mul_comm y x]
    rw [<- Int.mul_assoc x y (x * y)]
  rw [hsq r1 (a + r2), hsq r2 (a + r1)]
  have hlin : r1 * (a + r2) <= r2 * (a + r1) := by
    apply Int.le_of_sub_nonneg
    rw [Int.mul_add r2 a r1, Int.mul_add r1 a r2, Int.mul_comm r1 r2]
    rw [@Int.sub_eq_add_neg (r2 * a + r2 * r1) (r1 * a + r2 * r1), @Int.neg_add (r1 * a) (r2 * r1)]
    rw [Int.add_assoc (r2 * a) (r2 * r1) (-(r1 * a) + -(r2 * r1))]
    rw [Int.add_comm (-(r1 * a)) (-(r2 * r1)), <- Int.add_assoc (r2 * r1) (-(r2 * r1)) (-(r1 * a))]
    rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg (r2 * a) (r1 * a), <- Int.sub_mul r2 r1 a]
    exact Int.mul_nonneg (Int.sub_nonneg_of_le hrr) ha
  have h0l : 0 <= r1 * (a + r2) := Int.mul_nonneg hr1 (Int.add_nonneg ha (Int.le_trans hr1 hrr))
  exact Int.mul_le_mul hlin hlin h0l (Int.le_trans h0l hlin)

theorem epicyclicSq_nonneg {kRad kPhi : Int} (h1 : 0 <= kRad) (h2 : 0 <= kPhi) :
    0 <= epicyclicSq kRad kPhi := Int.add_nonneg h1 h2

theorem epicyclicSq_comm (kRad kPhi : Int) : epicyclicSq kRad kPhi = epicyclicSq kPhi kRad :=
  Int.add_comm kRad kPhi

theorem epicyclicSq_ge_rad {kRad kPhi : Int} (h2 : 0 <= kPhi) : kRad <= epicyclicSq kRad kPhi := by
  unfold epicyclicSq
  have h := Int.add_le_add_left h2 kRad
  rw [Int.add_zero] at h
  exact h

theorem epicyclicSq_ge_phi {kRad kPhi : Int} (h1 : 0 <= kRad) : kPhi <= epicyclicSq kRad kPhi := by
  unfold epicyclicSq
  have h := Int.add_le_add_right h1 kPhi
  rw [Int.zero_add] at h
  exact h

theorem epicyclicSq_mono {r1 r2 p1 p2 : Int} (hr : r1 <= r2) (hp : p1 <= p2) :
    epicyclicSq r1 p1 <= epicyclicSq r2 p2 := Int.add_le_add hr hp

end HernquistWormholeEpicyclic
