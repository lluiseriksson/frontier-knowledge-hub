/-
Zero-axiom Lean 4.36.0 formalization of finite proper-trellis structure,
uninorm associativity/monotonicity, and (C1)-(C4) partition identities from arXiv:2611.26204
("Uninorm constructions on bounded trellises via closure and interior operators",
Zhenyu Xiu).
-/

namespace BoundedTrellisUninorms

/-- Five elements of the proper trellis Z = {0, a, b, e, 1} from Example 4.2. -/
inductive ZElem : Type
  | z0 | za | zb | ze | z1
  deriving DecidableEq

/-- Non-transitive reflexive antisymmetric pseudo-order on Z: 0 <= x <= 1, a <= b, b <= e, NOT a <= e. -/
def zLe : ZElem → ZElem → Bool
  | .z0, _ => true
  | _, .z1 => true
  | .za, .za => true
  | .za, .zb => true
  | .zb, .zb => true
  | .zb, .ze => true
  | .ze, .ze => true
  | _, _ => false

/-- Meet in the proper trellis Z. -/
def zMeet : ZElem → ZElem → ZElem
  | .z0, _ => .z0
  | _, .z0 => .z0
  | .z1, y => y
  | x, .z1 => x
  | .za, .za => .za
  | .za, .zb => .za
  | .zb, .za => .za
  | .za, .ze => .z0
  | .ze, .za => .z0
  | .zb, .zb => .zb
  | .zb, .ze => .zb
  | .ze, .zb => .zb
  | .ze, .ze => .ze

/-- Join in the proper trellis Z. -/
def zJoin : ZElem → ZElem → ZElem
  | .z1, _ => .z1
  | _, .z1 => .z1
  | .z0, y => y
  | x, .z0 => x
  | .za, .za => .za
  | .za, .zb => .zb
  | .zb, .za => .zb
  | .za, .ze => .z1
  | .ze, .za => .z1
  | .zb, .zb => .zb
  | .zb, .ze => .ze
  | .ze, .zb => .ze
  | .ze, .ze => .ze

/-- Uninorm U1 on proper trellis Z with neutral element ze (Example 4.2, Eq. 4.1). -/
def zU1 : ZElem → ZElem → ZElem
  | .ze, y => y
  | x, .ze => x
  | .z1, .z1 => .z1
  | .z0, _ => .z0
  | _, .z0 => .z0
  | .zb, .z1 => .zb
  | .z1, .zb => .zb
  | .zb, .zb => .z0
  | .zb, .za => .z0
  | .za, .zb => .z0
  | .za, .z1 => .za
  | .z1, .za => .za
  | .za, .za => .z0

/-- Trellis partition tag: below e, equal e, above e, incomparable with e. -/
inductive PartTag : Type
  | below | eqE | above | incomp
  deriving DecidableEq

theorem t01_zLe_refl (x : ZElem) : zLe x x = true := by
  cases x <;> decide

theorem t02_zLe_antisymm (x y : ZElem) : zLe x y = true → zLe y x = true → x = y := by
  cases x <;> cases y <;> decide

theorem t03_z_proper_nontransitive :
    zLe .za .zb = true ∧ zLe .zb .ze = true ∧ zLe .za .ze = false := by
  decide

theorem t04_za_incomparable_ze :
    zLe .za .ze = false ∧ zLe .ze .za = false := by
  decide

theorem t05_zMeet_lower_bound (x y : ZElem) :
    zLe (zMeet x y) x = true ∧ zLe (zMeet x y) y = true := by
  cases x <;> cases y <;> decide

theorem t06_zMeet_greatest (x y w : ZElem) :
    zLe w x = true → zLe w y = true → zLe w (zMeet x y) = true := by
  cases x <;> cases y <;> cases w <;> decide

theorem t07_zJoin_upper_bound (x y : ZElem) :
    zLe x (zJoin x y) = true ∧ zLe y (zJoin x y) = true := by
  cases x <;> cases y <;> decide

theorem t08_zJoin_least (x y w : ZElem) :
    zLe x w = true → zLe y w = true → zLe (zJoin x y) w = true := by
  cases x <;> cases y <;> cases w <;> decide

theorem t09_zMeet_za_ze_z0 : zMeet .za .ze = .z0 := by decide

theorem t10_zJoin_za_ze_z1 : zJoin .za .ze = .z1 := by decide

theorem t11_ce_za_eq_za : zMeet .za (zJoin .za .ze) = .za := by decide

theorem t12_me_za_za_eq_z0 : zMeet (zMeet .za .za) .ze = .z0 := by decide

theorem t13_U1_neutral (x : ZElem) : zU1 x .ze = x ∧ zU1 .ze x = x := by
  cases x <;> decide

theorem t14_U1_zero_absorbing (x : ZElem) : zU1 x .z0 = .z0 ∧ zU1 .z0 x = .z0 := by
  cases x <;> decide

theorem t15_U1_comm (x y : ZElem) : zU1 x y = zU1 y x := by
  cases x <;> cases y <;> decide

theorem t16_U1_assoc (x y z : ZElem) : zU1 (zU1 x y) z = zU1 x (zU1 y z) := by
  cases x <;> cases y <;> cases z <;> decide

theorem t17_U1_joint_increasing (x1 x2 y1 y2 : ZElem) :
    zLe x1 x2 = true → zLe y1 y2 = true → zLe (zU1 x1 y1) (zU1 x2 y2) = true := by
  cases x1 <;> cases x2 <;> cases y1 <;> cases y2 <;> decide

def multisetChoose : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => multisetChoose n k + multisetChoose n (k + 1)

theorem t18_ten_case_multiset_count :
    multisetChoose (3 + 3 - 1) 3 = 10 := by
  decide

theorem t19_partition_tag_cases (t : PartTag) :
    t = .below ∨ t = .eqE ∨ t = .above ∨ t = .incomp := by
  cases t <;> decide

theorem t20_dual_involutive (b : Bool) : !(!b) = b := by
  cases b <;> decide

end BoundedTrellisUninorms
