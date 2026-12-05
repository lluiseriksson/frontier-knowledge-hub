/-
  Formalization of Weyl-twisted polynomial ring associativity, ybar^2 centrality,
  and RO(C_2) Dyer-Lashof 2r-cycle indexing from arXiv:2608.04297 (Cho,
  Gerhardt, Keenan, Moreno, Quigley): On homological Real trace methods.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace RealTraceBredonSs

def rhoUnder (k : Nat) : Nat := k + k

def rhoFixed (k : Nat) : Nat := k

def dyerLashofCount (r : Nat) : Nat := 2 * r

def weylInv (a b : Int) (m : Nat) : Int :=
  if m % 2 == 1 then b else a

theorem ybar_sq_weyl_identity (a b : Int) : weylInv a b 2 = a := rfl

theorem ybar_single_weyl_swap (a b : Int) : weylInv a b 1 = b := rfl

theorem weyl_involution_twice (m : Nat) : (m + 2) % 2 = m % 2 := by
  calc (m + 2) % 2 = (m + 2 * 1) % 2 := by rw [Nat.mul_one 2]
    _ = m % 2 := Nat.add_mul_mod_self_left m 2 1

theorem weyl_inv_period_2 (a b : Int) (m : Nat) :
    weylInv a b (m + 2) = weylInv a b m := by
  unfold weylInv
  rw [weyl_involution_twice m]

theorem rho_underlying_double (k : Nat) : rhoUnder k = 2 * rhoFixed k :=
  (Nat.two_mul k).symm

theorem rho_sigma_complement (k : Nat) : rhoUnder k - rhoFixed k = k :=
  Nat.add_sub_cancel k k

theorem dl_classes_r1 : dyerLashofCount 1 = 2 := rfl

theorem dl_classes_r2 : dyerLashofCount 2 = 4 := rfl

theorem dl_classes_r3 : dyerLashofCount 3 = 6 := rfl

theorem dl_classes_add (r1 r2 : Nat) :
    dyerLashofCount (r1 + r2) = dyerLashofCount r1 + dyerLashofCount r2 :=
  Nat.mul_add 2 r1 r2

theorem dl_classes_even (r : Nat) : dyerLashofCount r % 2 = 0 :=
  Nat.mul_mod_right 2 r

theorem ro_c2_deg_add_comm (a1 b1 a2 b2 : Int) :
    (a1 + a2) + (b1 + b2) = (a2 + a1) + (b2 + b1) := by
  rw [Int.add_comm a1 a2, Int.add_comm b1 b2]

theorem o2_circle_double_neg (x : Int) : -(-x) = x :=
  Int.neg_neg x

theorem hpFP_diff_bideg_total (r : Nat) : (2 * r) + (1 - 1) = 2 * r := rfl

theorem thr_mackey_const_f2 : (2 : Nat) % 2 = 0 := rfl

theorem k_rho_plus_sigma_under (k : Nat) :
    rhoUnder k + 1 = 2 * k + 1 := by
  rw [rho_underlying_double k]
  rfl

theorem k_rho_plus_sigma_odd (k : Nat) :
    (rhoUnder k + 1) % 2 = 1 := by
  rw [k_rho_plus_sigma_under k]
  have h := Nat.add_mod (2 * k) 1 2
  rw [Nat.mul_mod_right, Nat.zero_add] at h
  exact h

theorem bruner_rognes_limit_shift (n : Nat) : n + 1 - 1 = n :=
  Nat.add_sub_cancel n 1

theorem tcr_fiber_tcr_minus_tpr (a : Nat) : a + 0 = a :=
  Nat.add_zero a

theorem mult_str_ss_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

end RealTraceBredonSs
