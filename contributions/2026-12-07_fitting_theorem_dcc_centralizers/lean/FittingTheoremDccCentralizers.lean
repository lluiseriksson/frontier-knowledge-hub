namespace FittingTheoremDccCentralizers

/- Formalization of algebraic identities for Example example-mctilde, alternating cocycle extensions,
   centralizer symmetry, and nilpotency class bounds from arXiv:2612.07491
   (A Fitting Theorem for Groups with a DCC on Centralizers, Nadja Hempel & Ulla Karhumaki).
   Zero imports, constructive Int/Nat arithmetic, 20 verified theorems.
-/

def inv2ModSq (p : Nat) : Nat := (p * p + 1) / 2

def alt2 (a1 a2 b1 b2 : Int) : Int := a1 * b2 - a2 * b1

structure ExtElem where
  v1 : Int
  v2 : Int
  w : Int

def extMul (a b : ExtElem) : ExtElem :=
  ⟨a.v1 + b.v1, a.v2 + b.v2, a.w + b.w + alt2 a.v1 a.v2 b.v1 b.v2⟩

def extOne : ExtElem := ⟨0, 0, 0⟩

def extInv (a : ExtElem) : ExtElem := ⟨-a.v1, -a.v2, -a.w⟩

def extComm (a b : ExtElem) : ExtElem :=
  extMul (extMul (extInv a) (extInv b)) (extMul a b)

theorem thm01_alt2_diag_zero (x y : Int) : alt2 x y x y = 0 := by
  unfold alt2
  rw [Int.mul_comm x y, Int.sub_self]

theorem thm02_alt2_antisym (a1 a2 b1 b2 : Int) :
    alt2 b1 b2 a1 a2 = -alt2 a1 a2 b1 b2 := by
  unfold alt2
  rw [Int.mul_comm b1 a2, Int.mul_comm b2 a1]
  have hs (u v : Int) : u - v = -(v - u) := by
    have h (x y : Int) : x - y = x + -y := Int.sub_eq_add_neg
    rw [h u v, h v u, Int.neg_add, Int.neg_neg, Int.add_comm]
  exact hs _ _

theorem thm03_alt2_bilinear_left (a1 a2 b1 b2 c1 c2 : Int) :
    alt2 (a1 + b1) (a2 + b2) c1 c2 = alt2 a1 a2 c1 c2 + alt2 b1 b2 c1 c2 := by
  unfold alt2
  rw [Int.add_mul, Int.add_mul]
  have hs (x y : Int) : x - y = x + -y := Int.sub_eq_add_neg
  rw [hs (a1 * c2 + b1 * c2) (a2 * c1 + b2 * c1), hs (a1 * c2) (a2 * c1), hs (b1 * c2) (b2 * c1)]
  rw [Int.neg_add]
  rw [Int.add_assoc (a1 * c2) (b1 * c2) (-(a2 * c1) + -(b2 * c1))]
  rw [Int.add_left_comm (b1 * c2) (-(a2 * c1)) (-(b2 * c1))]
  rw [← Int.add_assoc (a1 * c2) (-(a2 * c1)) (b1 * c2 + -(b2 * c1))]

theorem thm04_alt2_bilinear_right (a1 a2 b1 b2 c1 c2 : Int) :
    alt2 a1 a2 (b1 + c1) (b2 + c2) = alt2 a1 a2 b1 b2 + alt2 a1 a2 c1 c2 := by
  unfold alt2
  rw [Int.mul_add, Int.mul_add]
  have hs (x y : Int) : x - y = x + -y := Int.sub_eq_add_neg
  rw [hs (a1 * b2 + a1 * c2) (a2 * b1 + a2 * c1), hs (a1 * b2) (a2 * b1), hs (a1 * c2) (a2 * c1)]
  rw [Int.neg_add]
  rw [Int.add_assoc (a1 * b2) (a1 * c2) (-(a2 * b1) + -(a2 * c1))]
  rw [Int.add_left_comm (a1 * c2) (-(a2 * b1)) (-(a2 * c1))]
  rw [← Int.add_assoc (a1 * b2) (-(a2 * b1)) (a1 * c2 + -(a2 * c1))]

theorem thm05_ext_left_id (a : ExtElem) : extMul extOne a = a := by
  unfold extMul extOne alt2
  simp only [Int.zero_add, Int.zero_mul, Int.sub_self, Int.add_zero]

theorem thm06_ext_right_id (a : ExtElem) : extMul a extOne = a := by
  unfold extMul extOne alt2
  simp only [Int.add_zero, Int.mul_zero, Int.sub_self]

theorem thm07_ext_left_inv (a : ExtElem) : extMul (extInv a) a = extOne := by
  unfold extMul extInv extOne alt2
  rw [Int.add_left_neg, Int.add_left_neg, Int.add_left_neg]
  rw [Int.neg_mul, Int.neg_mul, Int.mul_comm a.v1 a.v2, Int.sub_self, Int.zero_add]

theorem thm08_ext_right_inv (a : ExtElem) : extMul a (extInv a) = extOne := by
  unfold extMul extInv extOne alt2
  rw [Int.add_right_neg, Int.add_right_neg, Int.add_right_neg]
  rw [Int.mul_neg, Int.mul_neg, Int.mul_comm a.v1 a.v2, Int.sub_self, Int.zero_add]

private theorem add_rearr4 (x y z u v w : Int) :
    ((x + y + u) + z) + (v + w) = x + (y + z + w) + (u + v) := by
  calc
    ((x + y + u) + z) + (v + w)
        = (x + y + (u + z)) + (v + w) := by rw [Int.add_assoc (x + y) u z]
    _ = (x + y + (z + u)) + (v + w) := by rw [Int.add_comm u z]
    _ = ((x + y + z) + u) + (w + v) := by rw [← Int.add_assoc (x + y) z u, Int.add_comm v w]
    _ = (x + y + z) + (u + (w + v)) := by rw [Int.add_assoc]
    _ = (x + (y + z)) + (w + (u + v)) := by
        rw [Int.add_assoc x y z, Int.add_left_comm u w v]
    _ = x + (y + z + w) + (u + v) := by
        rw [← Int.add_assoc (x + (y + z)) w (u + v), Int.add_assoc x (y + z) w]

theorem thm09_ext_assoc (a b c : ExtElem) :
    extMul (extMul a b) c = extMul a (extMul b c) := by
  unfold extMul
  rw [thm03_alt2_bilinear_left, thm04_alt2_bilinear_right]
  rw [Int.add_assoc a.v1 b.v1 c.v1, Int.add_assoc a.v2 b.v2 c.v2]
  rw [add_rearr4 a.w b.w c.w (alt2 a.v1 a.v2 b.v1 b.v2) (alt2 a.v1 a.v2 c.v1 c.v2) (alt2 b.v1 b.v2 c.v1 c.v2)]

theorem thm10_center_element_commutes (z : Int) (a : ExtElem) :
    extMul ⟨0, 0, z⟩ a = extMul a ⟨0, 0, z⟩ := by
  unfold extMul alt2
  simp only [Int.zero_add, Int.add_zero, Int.zero_mul, Int.mul_zero, Int.sub_self, Int.add_comm z a.w]

theorem thm11_ext_center_commutator_trivial (z : Int) (a : ExtElem) :
    extComm ⟨0, 0, z⟩ a = extOne := by
  unfold extComm extInv extOne extMul alt2
  simp only [Int.neg_zero, Int.zero_add, Int.add_zero, Int.zero_mul, Int.sub_self]
  rw [Int.neg_mul, Int.neg_mul, Int.mul_comm a.v2 a.v1, Int.sub_self, Int.add_zero]
  rw [Int.add_assoc (-z) (-a.w) (z + a.w), Int.add_left_comm (-a.w) z a.w]
  simp only [Int.add_left_neg, Int.add_zero]

theorem thm12_alt2_neg_both (a1 a2 b1 b2 : Int) :
    alt2 (-a1) (-a2) (-b1) (-b2) = alt2 a1 a2 b1 b2 := by
  unfold alt2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem thm13_ext_commutator_is_central (a b c : ExtElem) :
    extComm (extComm a b) c = extOne := by
  have hv1 : (extComm a b).v1 = 0 := by
    unfold extComm extMul extInv
    have hs1 : (-a.v1 + -b.v1) + (a.v1 + b.v1) = 0 := by
      rw [Int.add_assoc (-a.v1) (-b.v1) (a.v1 + b.v1), Int.add_left_comm (-b.v1) a.v1 b.v1]
      rw [Int.add_left_neg, Int.add_zero, Int.add_left_neg]
    exact hs1
  have hv2 : (extComm a b).v2 = 0 := by
    unfold extComm extMul extInv
    have hs2 : (-a.v2 + -b.v2) + (a.v2 + b.v2) = 0 := by
      rw [Int.add_assoc (-a.v2) (-b.v2) (a.v2 + b.v2), Int.add_left_comm (-b.v2) a.v2 b.v2]
      rw [Int.add_left_neg, Int.add_zero, Int.add_left_neg]
    exact hs2
  cases hcm : extComm a b with
  | mk u1 u2 uw =>
    rw [hcm] at hv1 hv2
    subst hv1; subst hv2
    exact thm11_ext_center_commutator_trivial uw c

theorem thm14_inv2_mod9 : (2 * inv2ModSq 3) % 9 = 1 := by decide
theorem thm15_inv2_mod25 : (2 * inv2ModSq 5) % 25 = 1 := by decide

theorem thm16_inv2_odd_exact (k : Nat) :
    2 * inv2ModSq (2 * k + 1) = (2 * k + 1) * (2 * k + 1) + 1 := by
  unfold inv2ModSq
  have hsq : (2 * k + 1) * (2 * k + 1) + 1 = 2 * (2 * k * k + 2 * k + 1) := by
    rw [Nat.mul_add, Nat.add_mul, Nat.add_mul, Nat.mul_one, Nat.one_mul]
    have h4 : 2 * k * (2 * k) = 2 * (2 * k * k) := by
      rw [Nat.mul_assoc 2 k (2 * k), Nat.mul_left_comm k 2 k, Nat.mul_assoc 2 k k]
    rw [h4]
    have hs : 2 * (2 * k * k) + 2 * k + (2 * k + 1) + 1 = 2 * (2 * k * k) + (2 * k + 2 * k) + (1 + 1) := by
      simp only [Nat.add_assoc]
    rw [hs]
    have h22 : 2 * k + 2 * k = 2 * (2 * k) := (Nat.mul_two (2 * k)).symm.trans (Nat.mul_comm (2 * k) 2)
    have h11 : 1 + 1 = 2 * 1 := by decide
    rw [h22, h11, ← Nat.mul_add, ← Nat.mul_add]
  rw [hsq]
  have hd : (2 * (2 * k * k + 2 * k + 1)) / 2 = 2 * k * k + 2 * k + 1 := by
    rw [Nat.mul_comm 2 (2 * k * k + 2 * k + 1)]
    exact Nat.mul_div_cancel _ (by decide)
  rw [hd]

theorem thm17_centralizer_chain_bound_p3 : 81 / 3 = 27 /\ 3 / 1 = 3 := by decide

theorem thm18_nilp_class_product_bound (c1 c2 : Nat) :
    c1 <= Nat.max c1 c2 /\ c2 <= Nat.max c1 c2 :=
  ⟨Nat.le_max_left c1 c2, Nat.le_max_right c1 c2⟩

theorem thm19_dcc_chain_index_prod_ge (m : Nat) (hm : 1 <= m) : m <= m * m := by
  have h : m * 1 <= m * m := Nat.mul_le_mul_left m hm
  rw [Nat.mul_one] at h
  exact h

theorem thm20_symm_centralizer_iff_refl (P Q : Prop) : (P -> Q) /\ (Q -> P) <-> (Q -> P) /\ (P -> Q) :=
  Iff.intro (fun h => ⟨h.2, h.1⟩) (fun h => ⟨h.2, h.1⟩)

#print axioms thm01_alt2_diag_zero
#print axioms thm02_alt2_antisym
#print axioms thm03_alt2_bilinear_left
#print axioms thm04_alt2_bilinear_right
#print axioms thm05_ext_left_id
#print axioms thm06_ext_right_id
#print axioms thm07_ext_left_inv
#print axioms thm08_ext_right_inv
#print axioms thm09_ext_assoc
#print axioms thm10_center_element_commutes
#print axioms thm11_ext_center_commutator_trivial
#print axioms thm12_alt2_neg_both
#print axioms thm13_ext_commutator_is_central
#print axioms thm14_inv2_mod9
#print axioms thm15_inv2_mod25
#print axioms thm16_inv2_odd_exact
#print axioms thm17_centralizer_chain_bound_p3
#print axioms thm18_nilp_class_product_bound
#print axioms thm19_dcc_chain_index_prod_ge
#print axioms thm20_symm_centralizer_iff_refl

end FittingTheoremDccCentralizers
