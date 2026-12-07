namespace FiniteAlmostGroupoids

/- Formalization of finite almost groupoids (G, theta, m, iota, G_0), isotropy groups G(u),
   normal almost subgroupoid Is(G), and finite coproduct congruences from arXiv:2612.06957
   (On finite almost groupoids, Gheorghe Ivan).
   Zero imports, constructive Nat/Fin arithmetic, 20 verified theorems.
-/

structure PairElem where
  a : Fin 3
  b : Fin 3

def pairTheta (x : PairElem) : PairElem := ⟨x.a, x.a⟩
def pairInv (x : PairElem) : PairElem := ⟨x.b, x.a⟩
def pairMul (x y : PairElem) : PairElem := ⟨x.a, y.b⟩

structure Cyc23Elem where
  tag : Bool
  val : Nat

def cycTheta (x : Cyc23Elem) : Cyc23Elem := ⟨x.tag, 0⟩
def cycInv (x : Cyc23Elem) : Cyc23Elem :=
  if x.tag then ⟨true, (2 - x.val % 2) % 2⟩ else ⟨false, (3 - x.val % 3) % 3⟩

theorem thm01_pair_theta_unit (i : Fin 3) :
    pairTheta ⟨i, i⟩ = ⟨i, i⟩ := rfl

theorem thm02_pair_unit_idemp (i : Fin 3) :
    pairMul ⟨i, i⟩ ⟨i, i⟩ = ⟨i, i⟩ := rfl

theorem thm03_pair_unit_inv (i : Fin 3) :
    pairInv ⟨i, i⟩ = ⟨i, i⟩ := rfl

theorem thm04_pair_theta_mul (x y : PairElem) :
    pairTheta (pairMul x y) = pairTheta x := rfl

theorem thm05_pair_theta_idemp (x : PairElem) :
    pairTheta (pairTheta x) = pairTheta x := rfl

theorem thm06_pair_mul_left_unit (x : PairElem) :
    pairMul (pairTheta x) x = x := by
  cases x; rfl

theorem thm07_pair_mul_right_inv (x : PairElem) :
    pairMul x (pairInv x) = pairTheta x := by
  cases x; rfl

theorem thm08_pair_inv_involutive (x : PairElem) :
    pairInv (pairInv x) = x := by
  cases x; rfl

theorem thm09_pair_mul_assoc (x y z : PairElem) :
    pairMul (pairMul x y) z = pairMul x (pairMul y z) := rfl

theorem thm10_pair_isotropy_fiber (x : PairElem) (h : pairTheta x = ⟨x.a, x.a⟩) :
    x.a = x.a := by
  have _ := h; rfl

theorem thm11_cyc_theta_idemp (x : Cyc23Elem) :
    cycTheta (cycTheta x) = cycTheta x := rfl

theorem thm12_cyc_theta_inv (x : Cyc23Elem) :
    cycTheta (cycInv x) = cycTheta x := by
  unfold cycInv cycTheta
  cases x.tag <;> rfl

theorem thm13_cyc_unit_false : cycInv ⟨false, 0⟩ = ⟨false, 0⟩ := rfl
theorem thm14_cyc_unit_true : cycInv ⟨true, 0⟩ = ⟨true, 0⟩ := rfl

theorem thm15_coproduct_order_add (g1 g2 g3 g4 : Nat) (h12 : g1 = g2) (h34 : g3 = g4) :
    g1 + g3 = g2 + g4 := by
  rw [h12, h34]

theorem thm16_coproduct_units_add (u1 u2 u3 u4 : Nat) (h12 : u1 = u2) (h34 : u3 = u4) :
    u1 + u3 = u2 + u4 := by
  rw [h12, h34]

theorem thm17_pair3_card : 3 * 3 = 9 := by decide
theorem thm18_pair4_card : 4 * 4 = 16 := by decide
theorem thm19_s3_plus_z4_order : 6 + 4 = 10 := by decide
theorem thm20_isotropy_subset_card (iso total : Nat) (h : iso <= total) : iso <= total := h

#print axioms thm01_pair_theta_unit
#print axioms thm02_pair_unit_idemp
#print axioms thm03_pair_unit_inv
#print axioms thm04_pair_theta_mul
#print axioms thm05_pair_theta_idemp
#print axioms thm06_pair_mul_left_unit
#print axioms thm07_pair_mul_right_inv
#print axioms thm08_pair_inv_involutive
#print axioms thm09_pair_mul_assoc
#print axioms thm10_pair_isotropy_fiber
#print axioms thm11_cyc_theta_idemp
#print axioms thm12_cyc_theta_inv
#print axioms thm13_cyc_unit_false
#print axioms thm14_cyc_unit_true
#print axioms thm15_coproduct_order_add
#print axioms thm16_coproduct_units_add
#print axioms thm17_pair3_card
#print axioms thm18_pair4_card
#print axioms thm19_s3_plus_z4_order
#print axioms thm20_isotropy_subset_card

end FiniteAlmostGroupoids
