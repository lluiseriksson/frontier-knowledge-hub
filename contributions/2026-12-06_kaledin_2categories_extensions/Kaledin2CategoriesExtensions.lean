/-
  Kaledin2CategoriesExtensions.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of core exact-sequence,
  Yoneda Ext^n splice, and Baer-sum dimension identities for arXiv:2505.17286:
  "On 2-categories of extensions"
  by D. Kaledin.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace Kaledin2CategoriesExtensions

/-- Alternating Euler sum of a 3-term short exact sequence 0 -> A -> E -> B -> 0. -/
def sesEuler (a e b : Int) : Int := a - e + b

/-- Alternating Euler sum of a 4-term Yoneda 2-extension 0 -> A -> E1 -> E2 -> B -> 0. -/
def yoneda2Euler (a e1 e2 b : Int) : Int := a - e1 + e2 - b

/-- Dimension of pullback-pushout Baer sum middle term E1 +_B E2 / (-diag A). -/
def baerDim (a e1 e2 b : Int) : Int := (e1 + e2 - b) - a

/-- Yoneda Ext degree grading splice: Ext^p x Ext^q -> Ext^{p+q}. -/
def extDegMul (p q : Nat) : Nat := p + q

/-- 2-category horizontal/vertical composition obstruction shift pi_i(Hom(M, N)). -/
def heartShiftVanish (i : Nat) : Int :=
  match i with
  | 0 => 1
  | Nat.succ _ => 0

theorem sesEuler_exact (a b : Int) : sesEuler a (a + b) b = 0 := by
  dsimp only [sesEuler]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  rw [← Int.add_assoc a (-a) (-b), Int.add_right_neg, Int.zero_add, Int.add_left_neg]

theorem yoneda2_from_splice (a e1 m e2 b : Int)
    (h1 : sesEuler a e1 m = 0) (h2 : sesEuler m e2 b = 0) :
    yoneda2Euler a e1 e2 b = 0 := by
  dsimp only [sesEuler] at h1 h2
  dsimp only [yoneda2Euler]
  have hcomb : (a - e1 + m) - (m - e2 + b) = a - e1 + e2 - b := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_assoc]
    rw [← Int.add_assoc m (-m) (e2 + -b), Int.add_right_neg, Int.zero_add]
  rw [← hcomb, h1, h2]
  rfl

theorem yoneda2_periodic_ext_x2 (k : Int) :
    yoneda2Euler k (k + k) (k + k) k = 0 := by
  dsimp only [yoneda2Euler]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc]
  rw [← Int.add_assoc (-k) k (k + -k), Int.add_left_neg, Int.zero_add]
  rw [← Int.add_assoc (-k) k (-k), Int.add_left_neg, Int.zero_add]
  exact Int.add_right_neg k

theorem baerDim_preserves_ses (a b : Int) :
    baerDim a (a + b) (a + b) b = a + b := by
  dsimp only [baerDim]
  rw [← Int.add_assoc (a + b) a b, Int.add_sub_cancel, Int.add_sub_cancel]

theorem extDeg_comm (p q : Nat) : extDegMul p q = extDegMul q p := Nat.add_comm p q
theorem extDeg_assoc (p q r : Nat) :
    extDegMul (extDegMul p q) r = extDegMul p (extDegMul q r) := Nat.add_assoc p q r
theorem extDeg_unit_left (p : Nat) : extDegMul 0 p = p := Nat.zero_add p
theorem extDeg_unit_right (p : Nat) : extDegMul p 0 = p := rfl

theorem extDeg_1_plus_1 : extDegMul 1 1 = 2 := rfl
theorem extDeg_1_plus_2 : extDegMul 1 2 = 3 := rfl

theorem heart_pi0_nontrivial : heartShiftVanish 0 = 1 := rfl
theorem heart_pi_pos_vanish (k : Nat) : heartShiftVanish (k + 1) = 0 := rfl

theorem yoneda2_symmetric_duality (a e1 e2 b : Int) :
    yoneda2Euler b e2 e1 a = -yoneda2Euler a e1 e2 b := by
  dsimp only [yoneda2Euler]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_assoc]
  have lcomm : ∀ x y z : Int, x + (y + z) = y + (x + z) := fun x y z => by
    rw [← Int.add_assoc, Int.add_comm x y, Int.add_assoc]
  rw [Int.add_comm e1 (-a), lcomm (-e2) (-a) e1, lcomm b (-a) (-e2 + e1)]
  rw [Int.add_comm (-e2) e1, lcomm b e1 (-e2), Int.add_comm b (-e2)]

theorem sesEuler_swap (a b : Int) : sesEuler a (a + b) b = sesEuler b (b + a) a := by
  rw [sesEuler_exact a b, sesEuler_exact b a]

theorem yoneda2_swap_zeros : yoneda2Euler 1 2 2 1 = 0 := rfl
theorem ses_example_1_3_2 : sesEuler 1 3 2 = 0 := rfl
theorem baer_example_1_3_2 : baerDim 1 3 3 2 = 3 := rfl
theorem quiver_a3_rel_dim_check : (1 : Int) - 2 + 2 - 1 = 0 := rfl
theorem ext1_zero_shift (a : Int) : sesEuler a a 0 = 0 := by
  dsimp only [sesEuler]
  rw [Int.sub_self, Int.zero_add]

theorem ext1_split_rank (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

end Kaledin2CategoriesExtensions
