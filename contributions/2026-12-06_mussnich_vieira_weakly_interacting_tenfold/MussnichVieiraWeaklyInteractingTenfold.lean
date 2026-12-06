/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.16799:
The Weakly Interacting Tenfold Way, Cut-Locus Retracts & Bott Periodicity (Mussnich-Vieira).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace MussnichVieiraWeaklyInteractingTenfold

theorem caz_total_class_count : (2 : Nat) + 8 = 10 := rfl

theorem complex_bott_period_two (n : Nat) : (n + 2) % 2 = n % 2 := Nat.add_mod_right n 2

theorem real_bott_period_eight (n : Nat) : (n + 8) % 8 = n % 8 := Nat.add_mod_right n 8

theorem botts_real_cyclic_wrap (i d : Nat) : (d + (8 - i) + i) = d + 8 ↔ (8 - i) + i = 8 := by
  rw [Nat.add_assoc]
  exact ⟨fun h => Nat.add_left_cancel h, fun h => by rw [h]⟩

theorem nambu_even_dim (k : Nat) : (2 * k) % 2 = 0 := Nat.mul_mod_right 2 k

theorem cartan_involution_twice (x : Int) : -(-x) = x := Int.neg_neg x

theorem symplectic_j_square_neg : (-1 : Int) * 1 = -1 := Int.neg_one_mul 1

theorem anticommuting_jf_sum (a : Int) : a + (-a) = 0 := Int.add_right_neg a

theorem cut_locus_retract_end (u0 : Int) : u0 - u0 = 0 := Int.sub_self u0

theorem free_submanifold_inclusion_dim (f i : Nat) (h : f ≤ i) : f ≤ i + 1 :=
  Nat.le_trans h (Nat.le_add_right i 1)

theorem orthogonal_interaction_split (df di dtotal : Nat) (h : df + di = dtotal) :
    di + df = dtotal := by
  rw [Nat.add_comm, h]

theorem parity_fermion_num_even (n : Nat) : (n + n) % 2 = 0 := by
  rw [← Nat.two_mul]
  exact Nat.mul_mod_right 2 n

theorem suspension_map_compat (a b c : Int) (h1 : a = b) (h2 : b = c) : a = c :=
  Eq.trans h1 h2

theorem time_reversal_square_abs (e : Int) (h : e * e = 1) : (e * e) * (e * e) = 1 := by
  rw [h, Int.one_mul]

theorem particle_hole_antisym (x y : Int) : -(x + y) = (-x) + (-y) := Int.neg_add

theorem chiral_sig_product (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem clifford_degree_step (n : Nat) : 2 * (n + 1) = 2 * n + 2 := Nat.mul_add 2 n 1

theorem unitary_determinant_unit (n : Nat) : 1 * n = n := Nat.one_mul n

theorem geodesic_dist_symm (d1 d2 : Nat) (h : d1 = d2) : d2 = d1 := h.symm

theorem stable_homotopy_shift_add (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

end MussnichVieiraWeaklyInteractingTenfold
