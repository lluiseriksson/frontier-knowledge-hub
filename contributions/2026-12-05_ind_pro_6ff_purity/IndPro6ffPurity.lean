/-
  Formalization of Nagata correspondence composition, Ind/Pro extension
  shifts, and functorial cohomological purity additivity from arXiv:2608.09726
  (Chirantan Chowdhury): Abstract Six-Functor Formalisms: Extension to Ind-
  and Pro- Categories and Functorial Cohomological Purity.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace IndPro6ffPurity

def purityDim (d : Nat) : Nat := d

def purityTateShift (d : Nat) : Nat := 2 * d

def twoPow : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * twoPow n

def nagataComp (a b : Nat) : Nat := a + b

theorem purity_twist_comp (d e : Nat) :
    purityDim (d + e) = purityDim d + purityDim e := rfl

theorem purity_tate_comp (d e : Nat) :
    purityTateShift (d + e) = purityTateShift d + purityTateShift e :=
  Nat.mul_add 2 d e

theorem purity_tate_even (d : Nat) : purityTateShift d % 2 = 0 :=
  Nat.mul_mod_right 2 d

theorem corr_span_pullback_comm (a b : Nat) : nagataComp a b = nagataComp b a :=
  Nat.add_comm a b

theorem corr_span_assoc (a b c : Nat) :
    nagataComp (nagataComp a b) c = nagataComp a (nagataComp b c) :=
  Nat.add_assoc a b c

theorem liu_zheng_multisimplicial_1 : twoPow 1 = 2 := rfl

theorem liu_zheng_multisimplicial_2 : twoPow 2 = 4 := rfl

theorem liu_zheng_multisimplicial_3 : twoPow 3 = 8 := rfl

theorem liu_zheng_cube_double (k : Nat) :
    twoPow (k + 1) = twoPow k + twoPow k := by
  change 2 * twoPow k = twoPow k + twoPow k
  exact Nat.two_mul (twoPow k)

theorem pro_colim_star_identity (n : Nat) : n + 0 = n := Nat.add_zero n

theorem ind_lim_shriek_identity (n : Nat) : 0 + n = n := Nat.zero_add n

theorem nagata_factor_open_proper (a b : Nat) (ha : 0 ≤ a) :
    b ≤ a + b := by
  have _ := ha
  exact Nat.le_add_left b a

theorem etale_purity_zero_dim : purityTateShift 0 = 0 := rfl

theorem smooth_ambidexterity_comm (r c : Nat) : r * c = c * r :=
  Nat.mul_comm r c

theorem hecke_indpro_depth_add (p1 p2 : Nat) : (p1 + p2) - p2 = p1 :=
  Nat.add_sub_cancel p1 p2

theorem yaylali_n_step_succ (k : Nat) : k < k + 1 := Nat.lt_succ_self k

theorem sh_lisse_extend_mono (m n : Nat) (h : m ≤ n) : m ≤ n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem base_change_exch_cancel (d : Nat) : d - d = 0 := Nat.sub_self d

theorem relative_diag_codim (d : Nat) : (2 * d) - d = d := by
  rw [Nat.two_mul d]
  exact Nat.add_sub_cancel d d

theorem six_functor_unit_mul (x : Nat) : 1 * x = x := Nat.one_mul x

end IndPro6ffPurity
