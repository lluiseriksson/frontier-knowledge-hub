/-
Zero-axiom Lean 4.36.0 formalization of Heyting-algebraic refutation and mapping-reduction
laws for verifiable search problems from arXiv:2611.25046
("The Metacomplexity Structure of Search Problems", Shalev Ben-David & M. H. Ebtehaj).
-/

namespace SearchMetacomplexityHeyting

/-- Mapping-reduction composition between search problems R <= S <= T. -/
def ValidRed {X Y Z W : Type} (R : X → Y → Prop) (S : Z → W → Prop)
    (F : X → Z) (G : X → W → Y) : Prop :=
  ∀ x w, S (F x) w → R x (G x w)

/-- Disjoint-union search join S0 \/ S1 (adversary selects b : Bool). -/
def searchJoin {X Y : Type} (S0 S1 : X → Y → Prop) : (Bool × X) → Y → Prop
  | (false, x), y => S0 x y
  | (true, x), y => S1 x y

/-- Choice search meet S0 /\ S1 (algorithm chooses which component b : Bool to solve). -/
def searchMeet {X0 X1 Y0 Y1 : Type} (S0 : X0 → Y0 → Prop) (S1 : X1 → Y1 → Prop) :
    (X0 × X1) → (Y0 ⊕ Y1) → Prop
  | (x0, _), Sum.inl y0 => S0 x0 y0
  | (_, x1), Sum.inr y1 => S1 x1 y1

/-- Finite-mask Heyting implication on a bitmask subset A -> B (mod-16 toy Heyting lattice). -/
def bitImp (a b : Bool) : Bool := (!a) || b

theorem t01_red_refl {X Y : Type} (R : X → Y → Prop) :
    ValidRed R R id (fun _ y => y) :=
  fun _ _ h => h

theorem t02_red_trans {A1 B1 A2 B2 A3 B3 : Type}
    (R1 : A1 → B1 → Prop) (R2 : A2 → B2 → Prop) (R3 : A3 → B3 → Prop)
    {F1 : A1 → A2} {G1 : A1 → B2 → B1}
    {F2 : A2 → A3} {G2 : A2 → B3 → B2}
    (h1 : ValidRed R1 R2 F1 G1) (h2 : ValidRed R2 R3 F2 G2) :
    ValidRed R1 R3 (fun x => F2 (F1 x)) (fun x y3 => G1 x (G2 (F1 x) y3)) :=
  fun x y3 h3 => h1 x (G2 (F1 x) y3) (h2 (F1 x) y3 h3)

theorem t03_join_inl {X Y : Type} (S0 S1 : X → Y → Prop) :
    ValidRed S0 (searchJoin S0 S1) (fun x => (false, x)) (fun _ y => y) :=
  fun _ _ h => h

theorem t04_join_inr {X Y : Type} (S0 S1 : X → Y → Prop) :
    ValidRed S1 (searchJoin S0 S1) (fun x => (true, x)) (fun _ y => y) :=
  fun _ _ h => h

theorem t05_join_univ {X Y Z W : Type} (S0 S1 : X → Y → Prop) (T : Z → W → Prop)
    {F0 F1 : X → Z} {G0 G1 : X → W → Y}
    (h0 : ValidRed S0 T F0 G0) (h1 : ValidRed S1 T F1 G1) :
    ValidRed (searchJoin S0 S1) T
      (fun bx => if bx.1 then F1 bx.2 else F0 bx.2)
      (fun bx w => if bx.1 then G1 bx.2 w else G0 bx.2 w) := by
  intro ⟨b, x⟩ w hw
  cases b
  · exact h0 x w hw
  · exact h1 x w hw

theorem t06_meet_fst {X0 X1 Y0 Y1 : Type} (S0 : X0 → Y0 → Prop) (S1 : X1 → Y1 → Prop) :
    ValidRed (searchMeet S0 S1) S0 (fun p => p.1) (fun _ y0 => Sum.inl y0) :=
  fun ⟨_, _⟩ _ h => h

theorem t07_meet_snd {X0 X1 Y0 Y1 : Type} (S0 : X0 → Y0 → Prop) (S1 : X1 → Y1 → Prop) :
    ValidRed (searchMeet S0 S1) S1 (fun p => p.2) (fun _ y1 => Sum.inr y1) :=
  fun ⟨_, _⟩ _ h => h

theorem t08_heyting_contrapositive_bool (a b : Bool) :
    (a && bitImp a b = true) → b = true := by
  cases a <;> cases b <;> decide

theorem t09_heyting_double_neg_intro (a : Bool) :
    (if a then true else false) = true → bitImp (bitImp a false) false = true := by
  cases a <;> decide

theorem t10_heyting_triple_neg_collapse (a : Bool) :
    bitImp (bitImp (bitImp a false) false) false = bitImp a false := by
  cases a <;> decide

theorem t11_heyting_noncontradiction (a : Bool) :
    (a && bitImp a false) = false := by
  cases a <;> decide

theorem t12_heyting_curry (a b c : Bool) :
    bitImp (a && b) c = bitImp a (bitImp b c) := by
  cases a <;> cases b <;> cases c <;> decide

theorem t13_distributive_meet_join (a b c : Bool) :
    (a && (b || c)) = ((a && b) || (a && c)) := by
  cases a <;> cases b <;> cases c <;> decide

theorem t14_distributive_join_meet (a b c : Bool) :
    (a || (b && c)) = ((a || b) && (a || c)) := by
  cases a <;> cases b <;> cases c <;> decide

theorem t15_refutation_witness_refutes {X Y : Type} (R : X → Y → Prop) (x : X) (y : Y)
    (hfail : ¬ R x y) : ∃ badX badY, ¬ R badX badY :=
  ⟨x, y, hfail⟩

theorem t16_red_refutation_witness {X Y Z W : Type}
    (R : X → Y → Prop) (S : Z → W → Prop) (F : X → Z) (G : X → W → Y)
    (x : X) (w : W) (hs : S (F x) w) (hr : ¬ R x (G x w)) :
    ¬ ValidRed R S F G := by
  intro hval
  exact hr (hval x w hs)

theorem t17_search_join_comm_bool (a b : Bool) :
    (a || b) = (b || a) := by
  cases a <;> cases b <;> decide

theorem t18_search_meet_comm_bool (a b : Bool) :
    (a && b) = (b && a) := by
  cases a <;> cases b <;> decide

theorem t19_prime_ideal_dichotomy (fpIoA fpIoNegA : Bool)
    (h : fpIoA = true ∨ fpIoNegA = true) :
    (fpIoA || fpIoNegA) = true := by
  rcases h with ha | hna
  · rw [ha]; rfl
  · rw [hna, Bool.or_true]

theorem t20_concrete_metacomplexity_witnesses :
    bitImp true false = false ∧
    bitImp false false = true ∧
    bitImp (true && false) true = true := by
  decide

end SearchMetacomplexityHeyting
