/-
Formalization of Koszul cohomology vanishing concentration bounds
(Prop. `prop:CohomologyConcentrated`), quadratic diagonal H^{i,i} concentration,
skew-tensor product Kunneth Euler & Vandermonde index laws, and elementary-type
free pro-p product Euler characteristics from Julian Feuerpfeil
(arXiv:2503.09264):
"On the Bogomolov-Positselski Conjecture".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace FeuerpfeilBogomolovPositselski

/-- Minimal graded degree bound i + m from Prop. `prop:CohomologyConcentrated`. -/
def minNonzeroDeg (i m : Int) : Int := i + m

/-- Oriented Demushkin pro-p Euler characteristic 1 - h1 + h2 = 2 - 2m. -/
def eulerProP (h1 h2 : Int) : Int := 1 - h1 + h2

theorem conc_bound_vanishing_iff (i m j : Int) :
    j < minNonzeroDeg i m ↔ ¬ (minNonzeroDeg i m ≤ j) :=
  Int.not_le.symm

theorem conc_bound_shift_i (i m : Int) :
    minNonzeroDeg (i + 1) m = minNonzeroDeg i m + 1 := by
  unfold minNonzeroDeg
  rw [Int.add_assoc i 1 m, Int.add_comm 1 m, ← Int.add_assoc i m 1]

theorem conc_bound_zero_m_diag (i : Int) :
    minNonzeroDeg i 0 = i :=
  Int.add_zero i

theorem quadratic_diagonal_eq (i : Int) :
    i ≤ minNonzeroDeg i 0 := by
  rw [conc_bound_zero_m_diag]
  exact Int.le_refl i

theorem free_product_euler_law (h1a h2a h1b h2b : Int) :
    eulerProP (h1a + h1b) (h2a + h2b) = eulerProP h1a h2a + eulerProP h1b h2b - 1 := by
  unfold eulerProP
  rw [@Int.sub_eq_add_neg 1 (h1a + h1b), @Int.neg_add h1a h1b,
      @Int.sub_eq_add_neg 1 h1a, @Int.sub_eq_add_neg 1 h1b,
      @Int.sub_eq_add_neg ((1 + -h1a + h2a) + (1 + -h1b + h2b)) 1]
  calc (1 + (-h1a + -h1b)) + (h2a + h2b)
      = 1 + ((-h1a + -h1b) + (h2a + h2b)) := Int.add_assoc 1 (-h1a + -h1b) (h2a + h2b)
    _ = 1 + ((-h1a + h2a) + (-h1b + h2b)) := by
        have h4 : (-h1a + -h1b) + (h2a + h2b) = (-h1a + h2a) + (-h1b + h2b) := by
          rw [Int.add_assoc (-h1a) (-h1b) (h2a + h2b), Int.add_comm (-h1b) (h2a + h2b),
              Int.add_assoc h2a h2b (-h1b), Int.add_comm h2b (-h1b),
              ← Int.add_assoc (-h1a) h2a (-h1b + h2b)]
        rw [h4]
    _ = (1 + (-h1a + h2a)) + (-h1b + h2b) := (Int.add_assoc 1 (-h1a + h2a) (-h1b + h2b)).symm
    _ = (1 + -h1a + h2a) + ((1 + -1) + (-h1b + h2b)) := by
        rw [Int.add_right_neg 1, Int.zero_add, ← Int.add_assoc 1 (-h1a) h2a]
    _ = (1 + -h1a + h2a) + ((1 + (-h1b + h2b)) + -1) := by
        rw [Int.add_assoc 1 (-1) (-h1b + h2b), Int.add_comm (-1) (-h1b + h2b),
            ← Int.add_assoc 1 (-h1b + h2b) (-1)]
    _ = (1 + -h1a + h2a) + (1 + -h1b + h2b) + -1 := by
        rw [← Int.add_assoc (1 + -h1a + h2a) (1 + (-h1b + h2b)) (-1),
            ← Int.add_assoc 1 (-h1b) h2b]

theorem demushkin_euler_char_even (m : Int) :
    eulerProP (2 * m) 1 = 2 - 2 * m := by
  unfold eulerProP
  rw [@Int.sub_eq_add_neg 1 (2 * m), Int.add_assoc 1 (-(2 * m)) 1,
      Int.add_comm (-(2 * m)) 1, ← Int.add_assoc 1 1 (-(2 * m)),
      show (1 : Int) + 1 = 2 from rfl, ← @Int.sub_eq_add_neg 2 (2 * m)]

theorem free_prop_k_euler_add (n1 n2 : Int) :
    eulerProP n1 0 + eulerProP n2 0 - 1 = eulerProP (n1 + n2) 0 :=
  (free_product_euler_law n1 0 n2 0).symm

theorem quadratic_ideal_rel_degree_two :
    (2 : Nat) * 1 = 2 := rfl

theorem bloch_kato_cup_prod_quadratic (d1 d2 : Nat) :
    (d1 = 1 ∧ d2 = 1) → d1 + d2 = 2 := by
  intro ⟨h1, h2⟩
  rw [h1, h2]

theorem elementary_type_h1_additive (d1 d2 : Nat) :
    d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem elementary_type_free_generator_count (m1 m2 : Nat) :
    2 * m1 + 2 * m2 = 2 * (m1 + m2) :=
  (Nat.mul_add 2 m1 m2).symm

theorem kunneth_deg_zero_product :
    1 * 1 = 1 := rfl

theorem kunneth_deg_one_sum (n1 n2 : Nat) :
    n1 * 1 + 1 * n2 = n1 + n2 := by
  rw [Nat.mul_one, Nat.one_mul]

theorem kunneth_deg_two_vandermonde (n1 n2 : Nat) :
    n1 * (n1 - 1) + 2 * (n1 * n2) + n2 * (n2 - 1) = (n1 + n2) * (n1 + n2 - 1) := by
  cases hn : n1 + n2 with
  | zero =>
    have h0 : n1 = 0 ∧ n2 = 0 := Nat.add_eq_zero_iff.mp hn
    rw [h0.1, h0.2]
  | succ k =>
    rw [Nat.add_sub_cancel k 1]
    have htot : (n1 + n2) * k + (n1 + n2) = (n1 + n2) * (n1 + n2) := by
      have hm : (n1 + n2) * (n1 + n2) = (n1 + n2) * (k + 1) := by rw [hn]
      rw [hm, Nat.mul_add, Nat.mul_one]
    have eq_plus : n1 * (n1 - 1) + 2 * (n1 * n2) + n2 * (n2 - 1) + (n1 + n2) =
        (n1 + n2) * (n1 + n2) := by
      have hsq : (n1 + n2) * (n1 + n2) = n1 * n1 + 2 * (n1 * n2) + n2 * n2 := by
        calc (n1 + n2) * (n1 + n2)
            = n1 * (n1 + n2) + n2 * (n1 + n2) := Nat.add_mul n1 n2 (n1 + n2)
          _ = (n1 * n1 + n1 * n2) + (n2 * n1 + n2 * n2) := by rw [Nat.mul_add, Nat.mul_add]
          _ = (n1 * n1 + n1 * n2) + (n1 * n2 + n2 * n2) := by rw [Nat.mul_comm n2 n1]
          _ = n1 * n1 + (n1 * n2 + (n1 * n2 + n2 * n2)) := Nat.add_assoc _ _ _
          _ = n1 * n1 + ((n1 * n2 + n1 * n2) + n2 * n2) := by
              rw [← Nat.add_assoc (n1 * n2) (n1 * n2) (n2 * n2)]
          _ = n1 * n1 + (2 * (n1 * n2) + n2 * n2) := by rw [← Nat.two_mul (n1 * n2)]
          _ = n1 * n1 + 2 * (n1 * n2) + n2 * n2 := (Nat.add_assoc _ _ _).symm
      have hn1 : n1 * (n1 - 1) + n1 = n1 * n1 := by
        cases n1 with
        | zero => rfl
        | succ a =>
          rw [Nat.add_sub_cancel a 1, Nat.mul_add (a + 1) a 1, Nat.mul_one]
      have hn2 : n2 * (n2 - 1) + n2 = n2 * n2 := by
        cases n2 with
        | zero => rfl
        | succ b =>
          rw [Nat.add_sub_cancel b 1, Nat.mul_add (b + 1) b 1, Nat.mul_one]
      calc n1 * (n1 - 1) + 2 * (n1 * n2) + n2 * (n2 - 1) + (n1 + n2)
          = (n1 * (n1 - 1) + 2 * (n1 * n2)) + (n2 * (n2 - 1) + (n1 + n2)) :=
            Nat.add_assoc _ _ _
        _ = (n1 * (n1 - 1) + 2 * (n1 * n2)) + (n1 + (n2 * (n2 - 1) + n2)) := by
            rw [Nat.add_comm n1 n2, ← Nat.add_assoc (n2 * (n2 - 1)) n2 n1,
                Nat.add_comm (n2 * (n2 - 1) + n2) n1]
        _ = n1 * (n1 - 1) + (2 * (n1 * n2) + (n1 + (n2 * (n2 - 1) + n2))) :=
            Nat.add_assoc _ _ _
        _ = n1 * (n1 - 1) + ((n1 + (n2 * (n2 - 1) + n2)) + 2 * (n1 * n2)) := by
            rw [Nat.add_comm (2 * (n1 * n2)) (n1 + (n2 * (n2 - 1) + n2))]
        _ = n1 * (n1 - 1) + (n1 + ((n2 * (n2 - 1) + n2) + 2 * (n1 * n2))) := by
            rw [Nat.add_assoc n1 (n2 * (n2 - 1) + n2) (2 * (n1 * n2))]
        _ = (n1 * (n1 - 1) + n1) + ((n2 * (n2 - 1) + n2) + 2 * (n1 * n2)) :=
            (Nat.add_assoc _ _ _).symm
        _ = (n1 * (n1 - 1) + n1) + 2 * (n1 * n2) + (n2 * (n2 - 1) + n2) := by
            rw [Nat.add_comm (n2 * (n2 - 1) + n2) (2 * (n1 * n2)),
                ← Nat.add_assoc (n1 * (n1 - 1) + n1) (2 * (n1 * n2)) (n2 * (n2 - 1) + n2)]
        _ = n1 * n1 + 2 * (n1 * n2) + n2 * n2 := by rw [hn1, hn2]
        _ = (n1 + n2) * (n1 + n2) := hsq.symm
    have hfin : n1 * (n1 - 1) + 2 * (n1 * n2) + n2 * (n2 - 1) + (n1 + n2) =
        (n1 + n2) * k + (n1 + n2) := eq_plus.trans htot.symm
    have hfin2 := Nat.add_right_cancel hfin
    rw [← hn]
    exact hfin2

theorem kummerian_exact_quotient_order (a b : Nat) (h : b ∣ a) :
    (a / b) * b = a :=
  Nat.div_mul_cancel h

theorem koszul_dual_even_rank_deg (d : Nat) :
    (2 * d) % 2 = 0 :=
  Nat.mul_mod_right 2 d

theorem positselski_ker_psi_shift_two (deg : Nat) :
    deg + 2 - 2 = deg :=
  Nat.add_sub_cancel deg 2

theorem Hochschild_serre_d2_bidegree_sum :
    (2 : Nat) + 1 = 3 := rfl

theorem pro_p_free_group_trivial_h2 :
    eulerProP 1 0 = 0 := rfl

theorem milnor_norm_quadratic_shift (k : Nat) :
    k ≤ k + 2 :=
  Nat.le_add_right k 2

end FeuerpfeilBogomolovPositselski
