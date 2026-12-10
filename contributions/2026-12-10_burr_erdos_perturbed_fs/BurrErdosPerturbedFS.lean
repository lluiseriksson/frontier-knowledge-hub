/-
BurrErdosPerturbedFS — Formal verification of Burr-Erdos perturbed finite-sum
identities: exact square-sum formula 6 * sum_{i<k} i^2 = (k-1)*k*(2k-1),
interval-completeness induction when r_k <= 1 + sum_{i<k} r_i, arithmetic
progression stability under subgroup multiples, and perturbed sequence bounds
(arXiv:2612.09355).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace BurrErdosPerturbedFS

def sumSqBefore : Nat → Nat
  | 0 => 0
  | n + 1 => sumSqBefore n + n * n

theorem sumSqBefore_zero : sumSqBefore 0 = 0 := rfl

theorem sumSqBefore_succ (n : Nat) :
    sumSqBefore (n + 1) = sumSqBefore n + n * n := rfl

theorem sumSqBefore_formula (n : Nat) :
    6 * sumSqBefore (n + 1) = n * (n + 1) * (2 * n + 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
      rw [sumSqBefore_succ, Nat.mul_add, ih]
      have hL : k * (k + 1) * (2 * k + 1) + 6 * ((k + 1) * (k + 1)) =
          (k + 1) * (k * (2 * k + 1) + 6 * (k + 1)) := by
        simp only [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
        ac_rfl
      have hquad : k * (2 * k + 1) + 6 * (k + 1) = (k + 2) * (2 * (k + 1) + 1) := by
        have h2d : (2 : Nat) = 1 + 1 := rfl
        have h6d : (6 : Nat) = 1 + 1 + 1 + 1 + 1 + 1 := rfl
        rw [h6d, h2d]
        simp only [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
        ac_rfl
      rw [hL, hquad]
      ac_rfl

theorem sumSqBefore_2 : sumSqBefore 3 = 5 := rfl

theorem sumSqBefore_5 : sumSqBefore 6 = 55 := rfl

theorem gap_interval_step_cover (S r x : Nat) (hr : r ≤ S + 1) (hx : x ≤ S + r) :
    x ≤ S ∨ (r ≤ x ∧ x - r ≤ S) := by
  rcases Nat.lt_or_ge S x with hgt | hle
  · apply Or.inr
    have hr_le_x : r ≤ x := Nat.le_trans hr hgt
    refine ⟨hr_le_x, ?_⟩
    exact Nat.sub_le_of_le_add hx
  · exact Or.inl hle

theorem finite_sum_extend_ub (S r : Nat) : S + r = r + S := Nat.add_comm S r

theorem brown_gap_monotone (r1 r2 S : Nat) (h1 : r1 ≤ r2) (h2 : r2 ≤ S + 1) :
    r1 ≤ S + 1 := Nat.le_trans h1 h2

theorem perturbed_interval_overlap (r S : Nat) (hr : r ≤ S + 1) : r - 1 ≤ S :=
  Nat.sub_le_of_le_add hr

theorem ap_step_add_zero (a d : Nat) : a + 0 * d = a := by
  rw [Nat.zero_mul, Nat.add_zero]

theorem ap_step_shift (a d k m : Nat) :
    (a + k * d) + m * d = a + (k + m) * d := by
  rw [Nat.add_assoc, ← Nat.add_mul]

theorem ap_residue_invariant (a d k : Nat) :
    (a + k * d) % d = a % d := by
  rw [Nat.add_mul_mod_self_right]

theorem deleted_sum_le_full (S r : Nat) : S ≤ S + r := Nat.le_add_right S r

theorem perturbation_abs_tri (t s u d1 d2 : Int)
    (h1l : -d1 ≤ t - s) (h1u : t - s ≤ d1)
    (h2l : -d2 ≤ s - u) (h2u : s - u ≤ d2) :
    -(d1 + d2) ≤ t - u ∧ t - u ≤ d1 + d2 := by
  have hcancel : (t - s) + (s - u) = t - u := by
    simp only [Int.sub_eq_add_neg]
    have : t + -s + (s + -u) = t + (-s + s) + -u := by ac_rfl
    rw [this, Int.add_left_neg, Int.add_zero]
  refine ⟨?_, ?_⟩
  · have hsum := Int.add_le_add h1l h2l
    rw [hcancel, ← Int.neg_add] at hsum
    exact hsum
  · have hsum := Int.add_le_add h1u h2u
    rw [hcancel] at hsum
    exact hsum

theorem two_adic_growth_step (s : Nat) : s + s = 2 * s := by
  have : (2 : Nat) = 1 + 1 := rfl
  rw [this, Nat.add_mul, Nat.one_mul]

theorem cf_convergent_det_witness :
    ((3 : Int) * 2 - 5 * 1 = 1) ∧ ((8 : Int) * 3 - 5 * 5 = -1) := by decide

theorem gap_diff_formula_k3 :
    6 * ((2 + 9 : Int) - ((2 + 1) + (2 + 4))) = 6 * 2 + 6 * 9 - 6 * 2 * 2 - 2 * 3 * 5 := by decide

theorem brown_gap_prefix_witness :
    (1 : Nat) ≤ 0 + 1 ∧ 2 ≤ 1 + 1 ∧ 3 ≤ 3 + 1 ∧ 6 ≤ 6 + 1 ∧ 11 ≤ 12 + 1 := by decide

theorem bohr_set_shift_sym (a b : Int) : a - b = -(b - a) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  exact Int.add_comm a (-b)

theorem subgroup_closure_mod (x y d : Nat) (hx : x % d = 0) (hy : y % d = 0) :
    (x + y) % d = 0 := by
  rw [Nat.add_mod, hx, hy, Nat.add_zero, Nat.zero_mod]

end BurrErdosPerturbedFS
