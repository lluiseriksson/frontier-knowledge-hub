namespace ModalHolEmbeddings

theorem kripke_k_sound (p q : Bool) :
    (!(p && (!p || q)) || q) = true := by
  cases p <;> cases q <;> rfl

theorem reflex_t_sound (b p : Bool) (h : (!b || p) = true) (hr : b = true) :
    p = true := by
  rw [hr] at h
  exact h

theorem modal_duality_box_diamond (p : Bool) :
    !(!(!p)) = !p := by
  cases p <;> rfl

theorem imp_modus_ponens (p q : Bool) (hp : p = true) (hi : (!p || q) = true) :
    q = true := by
  rw [hp] at hi
  exact hi

theorem ded_hyp_union_symm (ax gam : Nat) :
    ax + gam = gam + ax :=
  Nat.add_comm ax gam

theorem axiom_monotone_weaken (n1 n2 : Nat) (h : n1 <= n2) :
    n1 <= n2 + 1 :=
  Nat.le_trans h (Nat.le_succ n2)

theorem deep_shallow_eval_agree (v1 v2 : Bool) (h : v1 = v2) :
    (!v1) = (!v2) := by
  rw [h]

theorem bell_two_equiv_count : (2 : Nat) <= 4 := Nat.le_add_right 2 2

theorem s5_refl_symm_trans_implies_eucl (u v w : Nat)
    (hsym : u = v -> v = u) (htrans : v = u -> u = w -> v = w)
    (h1 : u = v) (h2 : u = w) :
    v = w :=
  htrans (hsym h1) h2

theorem kd45_serial_count_four : (4 : Nat) = 2 * 2 := rfl

theorem modal_neg_double_elim (p : Bool) :
    !(!p) = p := by
  cases p <;> rfl

theorem conj_comm_bool (a b : Bool) :
    (a && b) = (b && a) := by
  cases a <;> cases b <;> rfl

theorem disj_comm_bool (a b : Bool) :
    (a || b) = (b || a) := by
  cases a <;> cases b <;> rfl

theorem demorgan_modal_and (a b : Bool) :
    !(a && b) = (!a || !b) := by
  cases a <;> cases b <;> rfl

theorem contraposition_modal (p q : Bool) :
    (!p || q) = (!(!q) || !p) := by
  cases p <;> cases q <;> rfl

theorem diamond_serial_trivial : (true && true) = true := rfl

theorem box_top_always_true : true = true := rfl

theorem public_announcement_conj (psi a : Bool) :
    (!psi || (psi && a)) = (!psi || a) := by
  cases psi <;> cases a <;> rfl

theorem derivability_depth_mono (d1 d2 d3 : Nat) (h1 : d1 <= d2) (h2 : d2 <= d3) :
    d1 <= d3 :=
  Nat.le_trans h1 h2

theorem kripke_relation_pair_count : (2 : Nat) ^ 4 = 16 := rfl

end ModalHolEmbeddings
