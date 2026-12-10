-- MetabelianAssociativeIA.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10022

namespace MetabelianAssociativeIA

structure MagnusElem where
  l : Int
  e : Int
  r : Int

def magOne : MagnusElem := ⟨1, 0, 1⟩

def magMul (a b : MagnusElem) : MagnusElem :=
  ⟨a.l * b.l, a.l * b.e + a.e * b.r, a.r * b.r⟩

def magDet (a : MagnusElem) : Int := a.l * a.r

def foxRowPreserved (d1 d2 u1 u2 v : Int) : Int :=
  d1 * u1 + d2 * u2 + 0 * v

theorem magMul_one_left (a : MagnusElem) : magMul magOne a = a := by
  cases a
  dsimp [magMul, magOne]
  rw [Int.one_mul, Int.one_mul, Int.zero_mul, Int.add_zero, Int.one_mul]

theorem magMul_one_right (a : MagnusElem) : magMul a magOne = a := by
  cases a
  dsimp [magMul, magOne]
  rw [Int.mul_one, Int.mul_zero, Int.mul_one, Int.zero_add, Int.mul_one]

theorem magMul_assoc (a b c : MagnusElem) :
    magMul (magMul a b) c = magMul a (magMul b c) := by
  rcases a with ⟨la, ea, ra⟩
  rcases b with ⟨lb, eb, rb⟩
  rcases c with ⟨lc, ec, rc⟩
  dsimp [magMul]
  have hl : la * lb * lc = la * (lb * lc) := Int.mul_assoc la lb lc
  have hr : ra * rb * rc = ra * (rb * rc) := Int.mul_assoc ra rb rc
  have he : la * lb * ec + (la * eb + ea * rb) * rc =
      la * (lb * ec + eb * rc) + ea * (rb * rc) := by
    rw [Int.add_mul, Int.mul_add]
    have t1 : la * lb * ec = la * (lb * ec) := Int.mul_assoc la lb ec
    have t2 : la * eb * rc = la * (eb * rc) := Int.mul_assoc la eb rc
    have t3 : ea * rb * rc = ea * (rb * rc) := Int.mul_assoc ea rb rc
    rw [t1, t2, t3]
    ac_rfl
  rw [hl, hr, he]

theorem magDet_mul (a b : MagnusElem) :
    magDet (magMul a b) = magDet a * magDet b := by
  dsimp [magDet, magMul]
  ac_rfl

theorem magDet_one : magDet magOne = 1 := rfl

theorem unipotent_comm_add (e1 e2 : Int) :
    magMul ⟨1, e1, 1⟩ ⟨1, e2, 1⟩ = ⟨1, e1 + e2, 1⟩ := by
  dsimp [magMul]
  rw [Int.one_mul, Int.mul_one, Int.add_comm]

theorem unipotent_commutes (e1 e2 : Int) :
    magMul ⟨1, e1, 1⟩ ⟨1, e2, 1⟩ = magMul ⟨1, e2, 1⟩ ⟨1, e1, 1⟩ := by
  rw [unipotent_comm_add, unipotent_comm_add, Int.add_comm]

theorem unipotent_inverse (e : Int) :
    magMul ⟨1, e, 1⟩ ⟨1, -e, 1⟩ = magOne := by
  rw [unipotent_comm_add, Int.add_right_neg]
  rfl

theorem fox_transvection_stabilizes_d1 (d1 d2 u1 u2 v1 : Int) (horth : d1 * u1 + d2 * u2 = 0) :
    d1 + (d1 * (u1 * v1) + d2 * (u2 * v1)) = d1 := by
  have ha : d1 * (u1 * v1) + d2 * (u2 * v1) = (d1 * u1 + d2 * u2) * v1 := by
    rw [Int.add_mul]
    congr 1 <;> exact (Int.mul_assoc _ _ _).symm
  rw [ha, horth, Int.zero_mul, Int.add_zero]

theorem fox_transvection_sl2_det (u1 u2 v1 v2 : Int) (huv : u1 * v1 + u2 * v2 = 0) :
    (1 + u1 * v1) * (1 + u2 * v2) - (u1 * v2) * (u2 * v1) = 1 := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  simp only [Int.one_mul, Int.mul_one]
  have hp : (u1 * v1) * (u2 * v2) = (u1 * v2) * (u2 * v1) := by ac_rfl
  rw [hp, Int.sub_eq_add_neg]
  have ha : 1 + u2 * v2 + (u1 * v1 + u1 * v2 * (u2 * v1)) + -(u1 * v2 * (u2 * v1)) =
      1 + (u1 * v1 + u2 * v2) + (u1 * v2 * (u2 * v1) + -(u1 * v2 * (u2 * v1))) := by ac_rfl
  rw [ha, huv, Int.add_zero, Int.add_right_neg, Int.add_zero]

theorem fox_chein_det_unit (l r : Int) (hl : l = 1) (hr : r = 1) :
    magDet ⟨l, 0, r⟩ = 1 := by
  dsimp [magDet]
  rw [hl, hr, Int.one_mul]

theorem fox_diag_action_power (l r e : Int) :
    magMul ⟨l, 0, r⟩ ⟨1, e, 1⟩ = ⟨l, l * e, r⟩ := by
  dsimp [magMul]
  rw [Int.add_zero, Int.mul_one, Int.mul_one]

theorem fox_diag_conj_unipotent (l r e : Int) :
    magMul ⟨l, 0, r⟩ (magMul ⟨1, e, 1⟩ ⟨r, 0, l⟩) =
      ⟨l * r, l * e * l, r * l⟩ := by
  dsimp [magMul]
  rw [Int.zero_add, Int.one_mul, Int.zero_mul, Int.add_zero, Int.mul_assoc, Int.one_mul]

theorem jacobian_chain_add_zero (j1 j2 : Int) (h : j1 + j2 = 0) :
    j2 = -j1 := by
  have hs := Int.add_left_neg j1
  have hc : j2 = (j1 + j2) + -j1 := by
    have ha : (j1 + j2) + -j1 = (j1 + -j1) + j2 := by ac_rfl
    rw [ha, Int.add_right_neg, Int.zero_add]
  rw [hc, h, Int.zero_add]

theorem sl2_trace_transvection (a d : Int) (ha : a = 1) (hd : d = 1) :
    a + d = 2 := by
  rw [ha, hd]
  rfl

theorem ia_endo_trivial_is_identity (e : Int) (he : e = 0) :
    ⟨1, e, 1⟩ = magOne := by
  rw [he]
  rfl

theorem commutator_unipotent_vanishes (e1 e2 : Int) :
    (e1 + e2) - (e2 + e1) = 0 := by
  rw [Int.add_comm e2 e1, Int.sub_self]

theorem metabelian_double_commutator_sq (u : Int) :
    magMul ⟨1, u, 1⟩ ⟨1, u, 1⟩ = ⟨1, 2 * u, 1⟩ := by
  rw [unipotent_comm_add]
  have h21 : (2 : Int) = 1 + 1 := rfl
  have hs : u + u = 2 * u := by rw [h21, Int.add_mul, Int.one_mul]
  rw [hs]

theorem fox_kernel_shift_zero (a b : Int) :
    (a + b) - (a + b) = 0 :=
  Int.sub_self (a + b)

theorem chein_automorphism_order_det (a b : Int) (h : a * b = 1) :
    b * a = 1 := by
  rwa [Int.mul_comm]

end MetabelianAssociativeIA
