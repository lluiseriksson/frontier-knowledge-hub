/-
Zero-axiom Lean 4.36.0 formalization of possibilistic conditional independence and
security-policy algebra from arXiv:2611.37046
("Violet: A Logical Framework for Information Security via Possibilistic Conditional Independence",
Flavio Ascari, Emanuele D'Osualdo, Deepak Garg, Ana Oliveira da Costa).
-/

namespace VioletConditionalIndependenceIfc

/-- Possibilistic independence predicate over finite pair realization relation R. -/
def isFactored {α β : Type} (R : α → β → Prop) : Prop :=
  (∃ a1, ∃ b1, R a1 b1) → ∀ a1 b1 a2 b2, R a1 b1 → R a2 b2 → R a1 b2

/-- Conditional independence over fiber family R_v indexed by conditioning value v. -/
def isCondFactored {γ α β : Type} (F : γ → α → β → Prop) : Prop :=
  ∀ v, isFactored (F v)

/-- Partitioning modality over finite list of boolean fibers: structural recursion avoids Quot.sound. -/
def partHolds {α : Type} (P : α → Bool) : List α → Bool
  | [] => true
  | x :: rest => P x && partHolds P rest

/-- Bool bit XOR for one-time pad masking `ex3`: (h + v) mod 2. -/
def otpMask (h v : Bool) : Bool := Bool.xor h v

theorem t01_factored_constant_low {α β : Type} (c : β) (A : α → Prop) :
    isFactored (fun a b => A a ∧ b = c) := by
  intro _ a1 b1 a2 b2 ⟨ha1, _⟩ ⟨_, hb2⟩
  exact ⟨ha1, hb2⟩

theorem t02_factored_cartesian_product {α β : Type} (A : α → Prop) (B : β → Prop) :
    isFactored (fun a b => A a ∧ B b) := by
  intro _ a1 b1 a2 b2 ⟨ha1, _⟩ ⟨_, hb2⟩
  exact ⟨ha1, hb2⟩

theorem t03_factored_symmetric {α β : Type} (R : α → β → Prop) (h : isFactored R) :
    isFactored (fun b a => R a b) := by
  intro ⟨b1, a1, hr⟩ x1 y1 x2 y2 h1 h2
  exact h ⟨a1, b1, hr⟩ y2 x2 y1 x1 h2 h1

theorem t04_cond_factored_strengthen {γ α β : Type} (F : γ → α → β → Prop)
    (hglob : ∀ v, isFactored (F v)) (v : γ) :
    isFactored (F v) :=
  hglob v

theorem t05_unconditional_implies_cond {γ α β : Type} (R : α → β → Prop)
    (h : isFactored R) :
    isCondFactored (fun (_ : γ) a b => R a b) :=
  fun _ => h

theorem t06_otp_mask_involutive (h v : Bool) :
    otpMask h (otpMask h v) = v := by
  cases h <;> cases v <;> decide

theorem t07_otp_mask_bijective (h b : Bool) :
    ∃ v : Bool, otpMask h v = b := by
  refine ⟨otpMask h b, t06_otp_mask_involutive h b⟩

theorem t08_otp_mask_factored (A : Nat → Prop) :
    isFactored (fun h (out : Bool) => A h ∧ ∃ v : Bool, otpMask (decide (h % 2 = 1)) v = out) := by
  intro _ h1 _ _ l2 ⟨ha1, _⟩ ⟨_, _⟩
  exact ⟨ha1, t07_otp_mask_bijective (decide (h1 % 2 = 1)) l2⟩

theorem t09_ex2_leaky_counterexample :
    ¬ isFactored (fun (h : Bool) (l : Bool) => h = l) := by
  intro hf
  have h1 : (true = false) := hf ⟨true, true, rfl⟩ true true false false rfl rfl
  exact Bool.noConfusion h1

theorem t10_ex1_two_h_mod2_zero (h : Nat) :
    (h + h) % 2 = 0 := by
  rw [← Nat.two_mul]
  exact Nat.mul_mod_right 2 h

theorem t11_ex1_deterministic_zero_secure (h : Nat) :
    2 * h % 2 = 0 :=
  Nat.mul_mod_right 2 h

theorem t12_declass_fiber_refines {z h l : Nat}
    (hz : (h = z ∨ h = z + 1) ∧ (l = z ∨ l = z + 1)) :
    (z = z ∧ (h = z ∨ h = z + 1)) ∧ (l = z ∨ l = z + 1) :=
  ⟨⟨rfl, hz.1⟩, hz.2⟩

theorem t13_declass_fiber_factored (z : Nat) :
    isFactored (fun h l => (h = z ∨ h = z + 1) ∧ (l = z ∨ l = z + 1)) :=
  t02_factored_cartesian_product (fun h => h = z ∨ h = z + 1) (fun l => l = z ∨ l = z + 1)

theorem t14_declass_unconditional_fails :
    ¬ isFactored (fun (z_h : Nat × Nat) (l : Nat) =>
      (z_h.2 = z_h.1 ∨ z_h.2 = z_h.1 + 1) ∧ (l = z_h.1 ∨ l = z_h.1 + 1)) := by
  intro hf
  have hp : (0 = 0 ∨ 0 = 1) ∧ (2 = 0 ∨ 2 = 1) :=
    hf ⟨(0, 0), 0, Or.inl rfl, Or.inl rfl⟩ (0, 0) 0 (2, 2) 2
      ⟨Or.inl rfl, Or.inl rfl⟩ ⟨Or.inl rfl, Or.inl rfl⟩
  rcases hp.2 with h20 | h21
  · exact (by decide : (2 : Nat) ≠ 0) h20
  · exact (by decide : (2 : Nat) ≠ 1) h21

theorem t15_prefix_leak_refutes_when :
    ¬ isFactored (fun (h : Bool) (lowPref : Bool) => h = lowPref) :=
  t09_ex2_leaky_counterexample

theorem t16_oplus_unit_l {α : Type} (P : α → Bool) (x0 : α) :
    partHolds P [x0] = P x0 := by
  unfold partHolds partHolds
  exact Bool.and_true (P x0)

theorem t17_oplus_cons_monotone {α : Type} (P Q : α → Bool) (xs : List α)
    (hpq : ∀ x, P x = true → Q x = true) (hall : partHolds P xs = true) :
    partHolds Q xs = true := by
  induction xs with
  | nil => rfl
  | cons x rest ih =>
    unfold partHolds at hall ⊢
    cases hpx : P x
    · rw [hpx, Bool.false_and] at hall
      exact Bool.noConfusion hall
    · rw [hpx, Bool.true_and] at hall
      rw [hpq x hpx, Bool.true_and]
      exact ih hall

theorem t18_oplus_frame_conj {α : Type} (f : Bool) (P : α → Bool) (xs : List α)
    (hf : f = true) (hall : partHolds P xs = true) :
    partHolds (fun x => f && P x) xs = true := by
  apply t17_oplus_cons_monotone P (fun x => f && P x) xs _ hall
  intro x hx
  simp [hf, hx]

theorem t19_declex_mod4_determines_mod2 (h : Nat) :
    (h % 4) % 2 = h % 2 := by
  have h4 : 4 = 2 * 2 := rfl
  rw [h4]
  exact Nat.mod_mul_left_mod h 2 2

theorem t20_concrete_violet_witnesses :
    otpMask true false = true ∧
    partHolds (fun x => decide (x < 4)) [0, 1, 2, 3] = true ∧
    (11 % 4) % 2 = 11 % 2 := by
  decide

end VioletConditionalIndependenceIfc
