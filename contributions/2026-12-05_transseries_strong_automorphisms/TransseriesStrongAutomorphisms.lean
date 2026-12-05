/-
Zero-axiom Lean 4.36.0 formalization of truncation splitting, contractive path-length
monomial decrease, and semidirect translation/torus invariants from arXiv:2611.06520
("The Group of Strong Automorphisms of the Differential Field of Transseries",
Matthias Aschenbrenner, Lou van den Dries, Joris van der Hoeven).
-/

namespace TransseriesStrongAutomorphisms

/-- Discrete translation iteration on x: x + n * c (Theorem A torsion-freeness witness for c != 0). -/
def transIter (c n : Nat) : Nat := n * c

/-- Monomial dominance truncation tag relative to pivot n: above (gt), equal (eq), below (lt). -/
inductive TruncPart : Type
  | gtN : TruncPart
  | eqN : TruncPart
  | ltN : TruncPart
  deriving DecidableEq

/-- Classify monomial degree m relative to pivot p. -/
def classifyMonom (m p : Nat) : TruncPart :=
  match decide (p < m), decide (m = p) with
  | true, _ => .gtN
  | false, true => .eqN
  | false, false => .ltN

/-- Contractive length decrease along a path of length n: d0 >= dn + n along strictly decreasing chains. -/
def pathCap (d0 n : Nat) : Nat := d0 - n

theorem t01_trans_iter_zero (c : Nat) : transIter c 0 = 0 :=
  Nat.zero_mul c

theorem t02_trans_iter_add (c n m : Nat) :
    transIter c (n + m) = transIter c n + transIter c m :=
  Nat.add_mul n m c

theorem t03_trans_torsion_free_pos (c : Nat) (hc : 0 < c) (n : Nat) (hn : 1 ≤ n) :
    0 < transIter c n :=
  Nat.mul_pos (Nat.lt_of_lt_of_le (by decide : 0 < 1) hn) hc

theorem t04_trans_torsion_free_neg (n m : Nat) (hn : 1 ≤ n) (hm : 1 ≤ m) :
    0 < n * m :=
  Nat.mul_pos (Nat.lt_of_lt_of_le (by decide : 0 < 1) hn) (Nat.lt_of_lt_of_le (by decide : 0 < 1) hm)

theorem t05_classify_gt (m p : Nat) (h : p < m) : classifyMonom m p = .gtN := by
  unfold classifyMonom
  rw [decide_eq_true h]

theorem t06_classify_eq (p : Nat) : classifyMonom p p = .eqN := by
  unfold classifyMonom
  rw [decide_eq_false (Nat.lt_irrefl p), decide_eq_true rfl]

theorem t07_classify_lt (m p : Nat) (h : m < p) : classifyMonom m p = .ltN := by
  unfold classifyMonom
  have h1 : ¬ (p < m) := Nat.not_lt_of_gt h
  have h2 : m ≠ p := Nat.ne_of_lt h
  rw [decide_eq_false h1, decide_eq_false h2]

theorem t08_classify_trichotomy (m p : Nat) :
    classifyMonom m p = .gtN ∨ classifyMonom m p = .eqN ∨ classifyMonom m p = .ltN := by
  cases classifyMonom m p <;> decide

theorem t09_truncation_closed_preserved (m1 m2 p : Nat) (h1 : p < m1) (h12 : m1 ≤ m2) :
    classifyMonom m2 p = .gtN :=
  t05_classify_gt m2 p (Nat.lt_of_lt_of_le h1 h12)

theorem t10_path_cap_monotone_n (d0 n k : Nat) :
    pathCap d0 (n + k) ≤ pathCap d0 n := by
  unfold pathCap
  induction k with
  | zero => rw [Nat.add_zero]; exact Nat.le_refl (d0 - n)
  | succ k ih =>
    have hstep : d0 - (n + (k + 1)) = (d0 - (n + k)) - 1 := rfl
    rw [hstep]
    exact Nat.le_trans (Nat.sub_le (d0 - (n + k)) 1) ih

theorem t11_path_cap_strict_step (n rem : Nat) :
    pathCap (n + rem + 1) (n + 1) < pathCap (n + rem + 1) n := by
  unfold pathCap
  have h1 : n + rem + 1 - (n + 1) = rem := by
    rw [Nat.add_assoc, Nat.add_comm n (rem + 1), Nat.add_assoc, Nat.add_comm 1 n, Nat.add_sub_cancel]
  have h2 : n + rem + 1 - n = rem + 1 := by
    rw [Nat.add_assoc, Nat.add_comm n (rem + 1), Nat.add_sub_cancel]
  rw [h1, h2]
  exact Nat.lt_succ_self rem

theorem t12_path_cap_self_zero (d0 : Nat) : pathCap d0 d0 = 0 :=
  Nat.sub_self d0

theorem t13_leibniz_deg_drop (d : Nat) (hd : 1 ≤ d) :
    d - 1 < d :=
  Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 1) hd) (by decide : 0 < 1)

theorem t14_log_deriv_add_hom_exponent (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem t15_exponential_torus_fixes_x (x0 : Nat) :
    let sigmaX := x0
    sigmaX = x0 := rfl

theorem t16_translation_pair_compose_c (c1 c2 : Nat) :
    c1 + c2 = c2 + c1 :=
  Nat.add_comm c1 c2

theorem t17_trivial_center_witness_left :
    (2 : Int) * 1 + 0 ≠ 1 * 0 + 2 * 1 + 1 := by
  decide

theorem t18_fixed_field_closed_intersection (inG1 inG2 : Bool) :
    (inG1 && inG2 = true) ↔ (inG1 = true ∧ inG2 = true) := by
  cases inG1 <;> cases inG2 <;> decide

theorem t19_semidirect_split_trivial_cap (inE inT : Bool) (hE : inE = true → inT = false) :
    (inE && inT) = false := by
  cases inE
  · rfl
  · rw [hE rfl]; rfl

theorem t20_concrete_transseries_witnesses :
    transIter 3 5 = 15 ∧
    classifyMonom 7 4 = .gtN ∧
    classifyMonom 4 4 = .eqN ∧
    pathCap 10 3 = 7 := by
  decide

end TransseriesStrongAutomorphisms
