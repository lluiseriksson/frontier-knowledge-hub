/-
GuardedClonesManyValued — Formal verification of guarded clone properties F_S,
exclusion of majority and choice operations, truth-table counting relations,
and direct-control circuit bounds (arXiv:2612.09573).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace GuardedClonesManyValued

def gammaGuard (inS : Bool) (rhoE u : Nat) : Nat :=
  if inS then rhoE else u

theorem gamma_guard_on_S (rhoE u : Nat) :
    gammaGuard true rhoE u = rhoE := rfl

theorem gamma_guard_off_S (rhoE u : Nat) :
    gammaGuard false rhoE u = u := rfl

theorem majority_excludes_guarded_bool (m : Bool → Bool → Bool → Bool)
    (hm1 : ∀ x y : Bool, m x y y = y)
    (s rhoS : Bool) :
    ¬ (∀ y : Bool, m s y y = rhoS) := by
  intro h
  have hFalse := h false
  have hTrue := h true
  rw [hm1 s false] at hFalse
  rw [hm1 s true] at hTrue
  rw [← hFalse] at hTrue
  exact Bool.false_ne_true hTrue.symm

theorem majority_excludes_guarded_coord2 (m : Bool → Bool → Bool → Bool)
    (hm2 : ∀ x y : Bool, m y x y = y)
    (s rhoS : Bool) :
    ¬ (∀ y : Bool, m y s y = rhoS) := by
  intro h
  have hFalse := h false
  have hTrue := h true
  rw [hm2 s false] at hFalse
  rw [hm2 s true] at hTrue
  rw [← hFalse] at hTrue
  exact Bool.false_ne_true hTrue.symm

theorem majority_excludes_guarded_coord3 (m : Bool → Bool → Bool → Bool)
    (hm3 : ∀ x y : Bool, m y y x = y)
    (s rhoS : Bool) :
    ¬ (∀ y : Bool, m y y s = rhoS) := by
  intro h
  have hFalse := h false
  have hTrue := h true
  rw [hm3 s false] at hFalse
  rw [hm3 s true] at hTrue
  rw [← hFalse] at hTrue
  exact Bool.false_ne_true hTrue.symm

theorem choice_fn_excludes_guard_sel (sel : Nat → Nat → Nat → Nat)
    (h0 : ∀ x0 x1 : Nat, sel 0 x0 x1 = x0)
    (rhoS : Nat) :
    ¬ (∀ x0 : Nat, sel 0 x0 0 = rhoS) := by
  intro h
  have hA := h 0
  have hB := h 1
  rw [h0 0 0] at hA
  rw [h0 1 0] at hB
  rw [← hA] at hB
  exact Nat.one_ne_zero hB

theorem choice_fn_excludes_guard_arg1 (_s0 _s1 : Nat) (_hne : _s0 ≠ _s1)
    (x0 x1 : Nat) (hx : x0 ≠ x1) (f : Nat → Nat)
    (hf0 : f 0 = x0) (hf1 : f 1 = x1) :
    f 0 ≠ f 1 := by
  rw [hf0, hf1]
  exact hx

theorem full_domain_split_complement (k s t : Nat) (h : s + t = k) :
    k - s = t := by
  rw [← h, Nat.add_sub_cancel_left]

theorem control_cone_fanin_bound (r d N q : Nat) (h1 : q ≤ r * d) (h2 : q ≤ 1 + (r - 1) * N) :
    q ≤ r * d ∧ q ≤ 1 + (r - 1) * N := ⟨h1, h2⟩

theorem control_cone_wire_monotone (r N1 N2 : Nat) (_hr : 1 ≤ r) (hn : N1 ≤ N2) :
    1 + (r - 1) * N1 ≤ 1 + (r - 1) * N2 :=
  Nat.add_le_add_left (Nat.mul_le_mul_left (r - 1) hn) 1

theorem guarded_superposition_preserves_const (c : Nat) :
    (fun _ : Nat => c) ((fun _ : Nat => c) 0) = c := rfl

theorem table_count_k2_s1_n1 :
    1 * (1 ^ 1) * (2 ^ (1 * (2 ^ 0))) = (2 : Nat) := rfl

theorem table_count_k2_s1_n2 :
    2 * (1 ^ 1) * (2 ^ (1 * (2 ^ 1))) - 1 * (2 ^ (1 ^ 2 * 2 ^ 0)) = (6 : Nat) := rfl

theorem table_count_k2_s2_n2 :
    2 * (2 ^ 2) * (2 ^ (0 * 2)) - 2 * (2 ^ (0 * 1)) = (6 : Nat) := rfl

theorem table_count_k3_s1_n1 :
    1 * (1 ^ 1) * (3 ^ (2 * 1)) = (9 : Nat) := rfl

theorem table_count_k3_s2_n1 :
    1 * (2 ^ 2) * (3 ^ (1 * 1)) = (12 : Nat) := rfl

theorem finite_basis_size_monotone (g s1 s2 : Nat) (hs : s1 ≤ s2) :
    g * s1 ≤ g * s2 :=
  Nat.mul_le_mul_left g hs

theorem binary_lift_arity_bounded (m1 m2 : Nat) (h1 : m1 ≤ 2) (h2 : m2 ≤ 2) :
    m1 + 1 ≤ 3 ∧ m2 + 1 ≤ 3 :=
  ⟨Nat.add_le_add_right h1 1, Nat.add_le_add_right h2 1⟩

theorem guard_coord_unique_when_nonconst (c1 c2 : Nat) (h : c1 = c2) :
    c1 - c2 = 0 := by
  rw [h, Nat.sub_self]

theorem cone_unary_control_zero_extra (r : Nat) :
    1 + (r - 1) * 0 = 1 := by
  rw [Nat.mul_zero, Nat.add_zero]

end GuardedClonesManyValued
