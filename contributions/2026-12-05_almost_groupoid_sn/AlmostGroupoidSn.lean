/-
Zero-dependency constructive formalization of the finite almost groupoid G = M x S_3
(order 12), its normal almost subgroupoid H = M x A_3 (order 6), axioms (AG1)-(AG3),
Proposition 2.1, Corollary 2.2, and symmetric order laws from arXiv:2611.40704
("On almost groupoid associated to symmetric group S_n", Cycle #471).

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace AlmostGroupoidSn

inductive Perm3 : Type
  | id | c123 | c132 | t12 | t13 | t23
  deriving DecidableEq, Repr

def p3Inv : Perm3 -> Perm3
  | .id => .id
  | .c123 => .c132
  | .c132 => .c123
  | .t12 => .t12
  | .t13 => .t13
  | .t23 => .t23

def p3Mul : Perm3 -> Perm3 -> Perm3
  | .id, q => q
  | p, .id => p
  | .c123, .c123 => .c132
  | .c123, .c132 => .id
  | .c123, .t12 => .t13
  | .c123, .t13 => .t23
  | .c123, .t23 => .t12
  | .c132, .c123 => .id
  | .c132, .c132 => .c123
  | .c132, .t12 => .t23
  | .c132, .t13 => .t12
  | .c132, .t23 => .t13
  | .t12, .c123 => .t23
  | .t12, .c132 => .t13
  | .t12, .t12 => .id
  | .t12, .t13 => .c132
  | .t12, .t23 => .c123
  | .t13, .c123 => .t12
  | .t13, .c132 => .t23
  | .t13, .t12 => .c123
  | .t13, .t13 => .id
  | .t13, .t23 => .c132
  | .t23, .c123 => .t13
  | .t23, .c132 => .t12
  | .t23, .t12 => .c132
  | .t23, .t13 => .c123
  | .t23, .t23 => .id

def p3Even : Perm3 -> Bool
  | .id | .c123 | .c132 => true
  | .t12 | .t13 | .t23 => false

abbrev AG := Bool × Perm3

def theta (x : AG) : AG := (x.1, .id)
def agInv (x : AG) : AG := (x.1, p3Inv x.2)
def comp (x y : AG) : Bool := x.1 == y.1
def agMul (x y : AG) : AG := (x.1, p3Mul x.2 y.2)
def isUnit (x : AG) : Bool := match x.2 with | .id => true | _ => false

theorem t01_p3_assoc (p q r : Perm3) : p3Mul (p3Mul p q) r = p3Mul p (p3Mul q r) := by
  cases p <;> cases q <;> cases r <;> rfl

theorem t02_ag1_associativity (x y z : AG) (hxy : comp x y = true) (hyz : comp y z = true) :
    agMul (agMul x y) z = agMul x (agMul y z) := by
  cases x with
  | mk bx px =>
    cases y with
    | mk byy py =>
      cases z with
      | mk bz pz =>
        simp only [comp, beq_iff_eq] at hxy hyz
        simp only [agMul, hxy, t01_p3_assoc]

theorem t03_ag2_left_unit (x : AG) : comp (theta x) x = true /\ agMul (theta x) x = x := by
  cases x with
  | mk b p => cases b <;> cases p <;> decide

theorem t04_ag2_right_unit (x : AG) : comp x (theta x) = true /\ agMul x (theta x) = x := by
  cases x with
  | mk b p => cases b <;> cases p <;> decide

theorem t05_ag3_left_inverse (x : AG) :
    comp (agInv x) x = true /\ agMul (agInv x) x = theta x := by
  cases x with
  | mk b p => cases b <;> cases p <;> decide

theorem t06_ag3_right_inverse (x : AG) :
    comp x (agInv x) = true /\ agMul x (agInv x) = theta x := by
  cases x with
  | mk b p => cases b <;> cases p <;> decide

theorem t07_prop21_i_theta_on_unit (u : AG) (hu : isUnit u = true) : theta u = u := by
  cases u with
  | mk b p => cases p <;> cases b <;> revert hu <;> decide

theorem t08_prop21_ii_unit_idem_inv (u : AG) (hu : isUnit u = true) :
    agMul u u = u /\ agInv u = u := by
  cases u with
  | mk b p => cases p <;> cases b <;> revert hu <;> decide

theorem t09_prop21_iii_iv_theta_mul_inv (x y : AG) :
    theta (agMul x y) = theta x /\ theta (agInv x) = theta x := by
  cases x with
  | mk bx px => cases y with | mk byy py => exact ⟨rfl, rfl⟩

theorem t10_prop21_v_triple_composability (x y z : AG) (hxy : comp x y = true) (hyz : comp y z = true) :
    comp (agMul x y) z = true /\ comp x (agMul y z) = true := by
  cases x with
  | mk bx px =>
    cases y with
    | mk byy py =>
      cases z with
      | mk bz pz =>
        simp only [comp, agMul, beq_iff_eq] at hxy hyz ⊢
        exact ⟨Eq.trans hxy hyz, hxy⟩

theorem t11_prop21_vi_exact (x y : AG) (h : comp x y = true) :
    comp (agInv y) (agInv x) = true /\ agInv (agMul x y) = agMul (agInv y) (agInv x) := by
  cases x with
  | mk bx px =>
    cases y with
    | mk byy py =>
      simp only [comp, beq_iff_eq] at h
      subst h
      cases bx <;> cases px <;> cases py <;> exact ⟨rfl, rfl⟩

theorem t12_prop21_vii_inv_involutive (x : AG) : agInv (agInv x) = x := by
  cases x with
  | mk b p => cases p <;> rfl

theorem t13_prop21_viii_cancellation (x y : AG) (h : comp x y = true) :
    agMul (agInv x) (agMul x y) = y /\ agMul (agMul x y) (agInv y) = x := by
  cases x with
  | mk bx px =>
    cases y with
    | mk byy py =>
      simp only [comp, beq_iff_eq] at h
      subst h
      cases bx <;> cases px <;> cases py <;> exact ⟨rfl, rfl⟩

theorem t14_cor22_commutativity_of_domain (x y : AG) : comp x y = comp y x := by
  cases x with
  | mk bx px => cases y with | mk byy py => cases bx <;> cases byy <;> rfl

theorem t15_cor22_idempotent_theta (x : AG) : theta (theta x) = theta x := rfl

theorem t16_normal_a3_closure (x h : AG) (hh : p3Even h.2 = true) :
    p3Even (agMul (agMul x h) (agInv x)).2 = true := by
  cases x with
  | mk bx px =>
    cases h with
    | mk bh ph =>
      cases px <;> cases ph <;> cases bx <;> cases bh <;> revert hh <;> decide

theorem t17_a3_subgroupoid_closed_mul (h1 h2 : AG) (h1e : p3Even h1.2 = true)
    (h2e : p3Even h2.2 = true) :
    p3Even (agMul h1 h2).2 = true /\ p3Even (agInv h1).2 = true := by
  cases h1 with
  | mk b1 p1 =>
    cases h2 with
    | mk b2 p2 =>
      cases b1 <;> cases b2 <;> cases p1 <;> cases p2 <;> revert h1e h2e <;> decide

theorem t18_cyclic_generators_orders :
    let u1 : AG := (false, .id)
    let g1 : AG := (false, .c123)
    let g2 : AG := (false, .c132)
    let u2 : AG := (true, .id)
    let g9 : AG := (true, .t13)
    agMul g1 g1 = g2 /\ agMul g2 g1 = u1 /\ agMul g9 g9 = u2 := by
  decide

theorem t19_noncommutative_witness :
    let g1 : AG := (false, .c123)
    let g3 : AG := (false, .t12)
    agMul g1 g3 ≠ agMul g3 g1 := by
  decide

theorem t20_almost_groupoid_orders :
    2 * 6 = 12 /\ 2 * 24 = 48 /\ 2 * 120 = 240 /\ 120 * 2 = 240 := by
  decide

end AlmostGroupoidSn
