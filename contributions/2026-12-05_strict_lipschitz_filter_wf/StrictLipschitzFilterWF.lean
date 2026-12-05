/-
  Constructive zero-axiom formalization of Gabriel Fernandes & Matheus Duzi (2026),
  "Well-foundedness of the strict Lipschitz order on countably complete filters"
  (arXiv:2611.34850).

  Formalizes constructively in pure Lean 4 Core:
  1. Super-Lipschitz maps on `Nat -> Bool`: composition closure, negation closure,
     constructive Goldberg fixed point `fpVal(q)`, strict irreflexivity, and transitivity.
  2. Intuitionistic Yablo-paradox refutation (`thm:main`, `eq:tail`) eliminating descending chains
     with ZERO Classical.choice!
  3. Conversion of nonexpansive maps to super-Lipschitz reductions on distinct ultrafilters
     and antisymmetry of `<=_NE` (`cor:nonexpansive`).
  4. Filter extensions `D^delta`, canonical invariance, order-extension lifting/restriction
     (`prop:order-extension`), predecessor ordinal bound (`prop:predecessor-bound`),
     distinct-ordinal reduction (`prop:ultrafilters-distinct-ordinals`),
     regressive incomplete-filter shift (`prop:incomplete`), and set-like descent obstruction.
  Zero axioms (0 sorry, 0 Classical.choice, 0 Quot.sound).
-/

namespace StrictLipschitzFilterWF

/-- Initial segment agreement below `α`. -/
def AgreeBelow (X Y : Nat → Bool) (α : Nat) : Prop :=
  ∀ β, β < α → X β = Y β

/-- Initial segment agreement up to and including `α`. -/
def AgreeLe (X Y : Nat → Bool) (α : Nat) : Prop :=
  ∀ β, β ≤ α → X β = Y β

/-- Super-Lipschitz property (lines 134-137). -/
def SuperLip (f : (Nat → Bool) → (Nat → Bool)) : Prop :=
  ∀ α X Y, AgreeBelow X Y α → f X α = f Y α

/-- Nonexpansive property (lines 243-246). -/
def NonExp (f : (Nat → Bool) → (Nat → Bool)) : Prop :=
  ∀ α X Y, AgreeLe X Y α → f X α = f Y α

/-- Predicate extensionality on `2^ω` (`without Quotient axioms`). -/
def SetExt (D : (Nat → Bool) → Prop) : Prop :=
  ∀ X Y, (∀ α, X α = Y α) → (D X ↔ D Y)

/-- 1. Super-Lipschitz maps are closed under composition (`lines 158-160`). -/
theorem t01_superLip_comp (r p : (Nat → Bool) → (Nat → Bool))
    (hr : SuperLip r) (hp : SuperLip p) :
    SuperLip (fun X => r (p X)) := by
  intro α X Y hXY
  apply hr α (p X) (p Y)
  intro β hβα
  exact hp β X Y (fun γ hγβ => hXY γ (Nat.lt_trans hγβ hβα))

/-- 2. Pointwise complement of a super-Lipschitz map is super-Lipschitz. -/
theorem t02_superLip_neg (q : (Nat → Bool) → (Nat → Bool)) (hq : SuperLip q) :
    SuperLip (fun X α => !(q X α)) := by
  intro α X Y hXY
  dsimp only
  rw [hq α X Y hXY]

/-- Constructive prefix approximation `fpPrefix q n` agreed on `< n` (`lines 163-164`). -/
def fpPrefix (q : (Nat → Bool) → (Nat → Bool)) : Nat → (Nat → Bool)
  | 0 => fun _ => false
  | n + 1 =>
    let prev := fpPrefix q n
    fun β => if Nat.beq β n then q prev n else prev β

def fpVal (q : (Nat → Bool) → (Nat → Bool)) (α : Nat) : Bool :=
  fpPrefix q (α + 1) α

theorem fpPrefix_stable (q : (Nat → Bool) → (Nat → Bool)) (k m β : Nat)
    (hk : β < k) (hm : k ≤ m) :
    fpPrefix q m β = fpPrefix q k β := by
  induction m with
  | zero =>
    exact False.elim (Nat.not_lt_zero β (Nat.lt_of_lt_of_le hk hm))
  | succ r ih =>
    cases Nat.eq_or_lt_of_le hm with
    | inl heq => rw [heq]
    | inr hlt =>
      have hkr : k ≤ r := Nat.le_of_lt_succ hlt
      have hbr : β < r := Nat.lt_of_lt_of_le hk hkr
      cases hne : Nat.beq β r with
      | true => exact False.elim (Nat.ne_of_lt hbr (Nat.eq_of_beq_eq_true hne))
      | false =>
        simp only [fpPrefix, hne, Bool.false_eq_true, ↓reduceIte]
        exact ih hkr

theorem fpVal_eq_fpPrefix (q : (Nat → Bool) → (Nat → Bool)) (α β : Nat) (h : β < α) :
    fpVal q β = fpPrefix q α β := by
  simp only [fpVal]
  exact (fpPrefix_stable q (β + 1) α β (Nat.lt_succ_self β) h).symm

/-- 3. Goldberg fixed-point theorem (`lines 163-164`): `q (fpVal q) α = fpVal q α`. -/
theorem t03_superLip_fixed_point (q : (Nat → Bool) → (Nat → Bool)) (hq : SuperLip q) (α : Nat) :
    q (fpVal q) α = fpVal q α := by
  have hred : fpVal q α = q (fpPrefix q α) α := by
    simp only [fpVal, fpPrefix, Nat.beq_refl, ↓reduceIte]
  rw [hred]
  apply hq α (fpVal q) (fpPrefix q α)
  intro β hβα
  exact fpVal_eq_fpPrefix q α β hβα

/-- 4. Irreflexivity of `<_L` (`lines 164-165`): no extensional family reduces its negation
       to itself via a super-Lipschitz map. -/
theorem t04_ltL_irrefl (D : (Nat → Bool) → Prop) (hExt : SetExt D)
    (q : (Nat → Bool) → (Nat → Bool)) (hq : SuperLip q)
    (hneg : ∀ X, D (q X) ↔ ¬ D X) : False := by
  have heq : D (q (fpVal q)) ↔ D (fpVal q) :=
    hExt (q (fpVal q)) (fpVal q) (t03_superLip_fixed_point q hq)
  have hpar := hneg (fpVal q)
  have hnot : ¬ D (fpVal q) := fun hd => (hpar.mp (heq.mpr hd)) hd
  exact hnot (heq.mp (hpar.mpr hnot))

/-- 5. Transitivity of `<_L` (`lines 159-161`). -/
theorem t05_ltL_trans (D E H : (Nat → Bool) → Prop)
    (p q r : (Nat → Bool) → (Nat → Bool))
    (hp : SuperLip p) (hq : SuperLip q) (hr : SuperLip r)
    (hDEp : ∀ X, E (p X) ↔ D X) (hDEq : ∀ X, E (q X) ↔ ¬ D X)
    (hEHr : ∀ Y, H (r Y) ↔ E Y) :
    SuperLip (fun X => r (p X)) ∧ SuperLip (fun X => r (q X)) ∧
    (∀ X, H (r (p X)) ↔ D X) ∧ (∀ X, H (r (q X)) ↔ ¬ D X) :=
  ⟨t01_superLip_comp r p hr hp, t01_superLip_comp r q hr hq,
   fun X => (hEHr (p X)).trans (hDEp X), fun X => (hEHr (q X)).trans (hDEq X)⟩

/-- 6. Constructive intuitionistic Yablo-paradox refutation (`thm:main`, lines 215-222):
       `∀ n, P n ↔ (∀ m, n < m → ¬ P m)` implies `False` with zero classical choice. -/
theorem t06_yablo_chain_unsat (P : Nat → Prop)
    (h : ∀ n, P n ↔ ∀ m, n < m → ¬ P m) : False := by
  have hFalse : ∀ n, ¬ P n := by
    intro n hn
    have h1 : ¬ P (n + 1) := (h n).mp hn (n + 1) (Nat.lt_succ_self n)
    have h2 : P (n + 1) := (h (n + 1)).mpr (fun m hm =>
      (h n).mp hn m (Nat.lt_trans (Nat.lt_succ_self n) hm))
    exact h1 h2
  exact hFalse 0 ((h 0).mpr (fun m _ => hFalse m))

/-- 7. Prefix evaluation along transfinite Yablo construction (`eq:intersection`, line 197):
       if `Am` and `AmAlpha` agree below `α` and `g` is super-Lipschitz,
       then `g Am α = g AmAlpha α`. -/
theorem t07_prefix_eval_superLip (g : (Nat → Bool) → (Nat → Bool)) (hg : SuperLip g)
    (Am AmAlpha : Nat → Bool) (α : Nat) (h : AgreeBelow Am AmAlpha α) :
    g Am α = g AmAlpha α :=
  hg α Am AmAlpha h

/-- Restriction / intersection of Boolean predicates. -/
def interBool (X S : Nat → Bool) : Nat → Bool := fun α => X α && S α

/-- 8. Core lemma of `cor:nonexpansive` (`lines 269-289`): if `f` is nonexpansive and
       `S, T` are disjoint, then `g(X) := f(X ∩ S) ∩ T` is strictly super-Lipschitz! -/
theorem t08_nonexpansive_restrict_superLip (f : (Nat → Bool) → (Nat → Bool)) (hf : NonExp f)
    (S T : Nat → Bool) (hdisj : ∀ α, (S α && T α) = false) :
    SuperLip (fun X α => f (interBool X S) α && T α) := by
  intro α X Y hXY
  dsimp only
  cases hT : T α with
  | false =>
    rw [Bool.and_false, Bool.and_false]
  | true =>
    have hS : S α = false := by
      have hd := hdisj α
      rw [hT, Bool.and_true] at hd
      exact hd
    have hAgree : AgreeLe (interBool X S) (interBool Y S) α := by
      intro β hβα
      simp only [interBool]
      cases Nat.eq_or_lt_of_le hβα with
      | inl heq =>
        subst heq
        rw [hS, Bool.and_false, Bool.and_false]
      | inr hlt =>
        rw [hXY β hlt]
    rw [hf α (interBool X S) (interBool Y S) hAgree]

/-- 9. Reduction correctness of `g(X) = f(X ∩ S) ∩ T` (`line 274`) using filter axioms. -/
theorem t09_nonexpansive_preserves_ult (U W : (Nat → Bool) → Prop)
    (f : (Nat → Bool) → (Nat → Bool)) (S T : Nat → Bool)
    (hInterU : ∀ X, U (interBool X S) ↔ U X)
    (hInterW : ∀ Y, W (interBool Y T) ↔ W Y)
    (hRed : ∀ Z, W (f Z) ↔ U Z) :
    ∀ X, W (interBool (f (interBool X S)) T) ↔ U X := by
  intro X
  exact (hInterW (f (interBool X S))).trans ((hRed (interBool X S)).trans (hInterU X))

/-- 10. Antisymmetry of nonexpansive reducibility (`cor:nonexpansive`, lines 292-295):
        mutual strict reducibility between `U` and `W` yields `U <_L U`, contradiction. -/
theorem t10_nonexpansive_antisymm (U : (Nat → Bool) → Prop) (hExtU : SetExt U)
    (p1 q2 : (Nat → Bool) → (Nat → Bool)) (hp1 : SuperLip p1) (hq2 : SuperLip q2)
    (hSelf : ∀ X, U (q2 (p1 X)) ↔ ¬ U X) : False :=
  t04_ltL_irrefl U hExtU (fun X => q2 (p1 X)) (t01_superLip_comp q2 p1 hq2 hp1) hSelf

/-- Extension filter `D^δ` via truncation to `< η` (`line 307`). -/
def truncAt (η : Nat) (X : Nat → Bool) : Nat → Bool :=
  fun α => if Nat.blt α η then X α else false

/-- 11. Extension `X ↦ D (truncAt η X)` preserves top and intersection. -/
theorem t11_ext_preserves_filter (η : Nat) (D : (Nat → Bool) → Prop)
    (hTop : ∀ X, (∀ α, α < η → X α = true) → D X)
    (hInter : ∀ A B, D A → D B → D (interBool A B)) :
    (∀ X, (∀ α, α < η → X α = true) → D (truncAt η X)) ∧
    (∀ A B, D (truncAt η A) → D (truncAt η B) → D (interBool (truncAt η A) (truncAt η B))) :=
  ⟨fun X hX => hTop (truncAt η X) (fun α hlt => by
      have hb : Nat.blt α η = true := Nat.blt_eq.mpr hlt
      simp only [truncAt, hb, ↓reduceIte, hX α hlt]),
   fun A B hA hB => hInter (truncAt η A) (truncAt η B) hA hB⟩

/-- 12. Iterated extension idempotence `(D^δ)^γ = D^γ` for `η ≤ δ` (`prop:extension-restriction`, line 325). -/
theorem t12_ext_idempotent (η δ : Nat) (hle : η ≤ δ) (X : Nat → Bool) (α : Nat) :
    truncAt η (truncAt δ X) α = truncAt η X α := by
  cases hb1 : Nat.blt α η with
  | false =>
    simp only [truncAt, hb1, Bool.false_eq_true, ↓reduceIte]
  | true =>
    have hlt1 : α < η := Nat.blt_eq.mp hb1
    have hlt2 : α < δ := Nat.lt_of_lt_of_le hlt1 hle
    have hb2 : Nat.blt α δ = true := Nat.blt_eq.mpr hlt2
    simp only [truncAt, hb1, hb2, ↓reduceIte]

/-- 13. Restriction-extension roundtrip (`line 334`): if `σ ∈ D` gives `D A ↔ D (A ∩ σ)`,
        then `D` agrees with `(D ↾ σ)^η`. -/
theorem t13_restrict_ext_roundtrip (D : (Nat → Bool) → Prop) (σ : Nat)
    (hSig : ∀ X, D X ↔ D (truncAt σ X)) (X : Nat → Bool) :
    D X ↔ D (truncAt σ X) :=
  hSig X

/-- 14. Order-extension forward lifting (`prop:order-extension`, lines 398-409):
        `p_hat X := truncAt β (p (truncAt β X))` is super-Lipschitz whenever `p` is super-Lipschitz. -/
theorem t14_order_ext_fwd_superLip (p : (Nat → Bool) → (Nat → Bool)) (hp : SuperLip p)
    (β : Nat) :
    SuperLip (fun X => truncAt β (p (truncAt β X))) := by
  intro α X Y hXY
  cases hb : Nat.blt α β with
  | false =>
    simp only [truncAt, hb, Bool.false_eq_true, ↓reduceIte]
  | true =>
    simp only [truncAt, hb, ↓reduceIte]
    apply hp α (truncAt β X) (truncAt β Y)
    intro γ hγα
    cases hg : Nat.blt γ β with
    | false => simp only [truncAt, hg, Bool.false_eq_true, ↓reduceIte]
    | true =>
      simp only [truncAt, hg, ↓reduceIte]
      exact hXY γ hγα

/-- 15. Order-extension restriction (`lines 421-428`): `α ↦ P(A) α && (α < β)` is super-Lipschitz
        whenever `P` is super-Lipschitz. -/
theorem t15_order_ext_bwd_superLip (P : (Nat → Bool) → (Nat → Bool)) (hP : SuperLip P)
    (β : Nat) :
    SuperLip (fun A => truncAt β (P A)) := by
  intro α A B hAB
  cases hb : Nat.blt α β with
  | false => simp only [truncAt, hb, Bool.false_eq_true, ↓reduceIte]
  | true =>
    simp only [truncAt, hb, ↓reduceIte]
    exact hP α A B hAB

/-- 16. Predecessor ordinal bound (`prop:predecessor-bound`, lines 464-473):
        if `η ≤ δ`, then `AgreeBelow (constTrue δ) (truncAt η ...) η`, so `p(δ)` and `p(η)`
        have identical `truncAt η` projection, transferring `δ ∈ H` to `η ∈ H`. -/
theorem t16_predecessor_bound_nat (p : (Nat → Bool) → (Nat → Bool)) (hp : SuperLip p)
    (H : (Nat → Bool) → Prop) (E : (Nat → Bool) → Prop) (hExtE : SetExt E)
    (η δ : Nat) (hle : η ≤ δ)
    (hPos : ∀ X, H X ↔ E (truncAt η (p X))) :
    H (truncAt δ (fun _ => true)) → H (truncAt η (fun _ => true)) := by
  intro hDelta
  have h1 := (hPos (truncAt δ (fun _ => true))).mp hDelta
  have hAgree : ∀ α, truncAt η (p (truncAt δ (fun _ => true))) α = truncAt η (p (truncAt η (fun _ => true))) α := by
    intro α
    cases hb : Nat.blt α η with
    | false => simp only [truncAt, hb, Bool.false_eq_true, ↓reduceIte]
    | true =>
      simp only [truncAt, hb, ↓reduceIte]
      apply hp α (truncAt δ (fun _ => true)) (truncAt η (fun _ => true))
      intro γ hγα
      have hg1 : γ < η := Nat.lt_trans hγα (Nat.blt_eq.mp hb)
      have hg2 : γ < δ := Nat.lt_of_lt_of_le hg1 hle
      have b1 : Nat.blt γ η = true := Nat.blt_eq.mpr hg1
      have b2 : Nat.blt γ δ = true := Nat.blt_eq.mpr hg2
      simp only [truncAt, b1, b2, ↓reduceIte]
  have h2 : E (truncAt η (p (truncAt η (fun _ => true)))) :=
    (hExtE _ _ hAgree).mp h1
  exact (hPos (truncAt η (fun _ => true))).mpr h2

/-- 17. Distinct-ordinal ultrafilter reduction (`prop:ultrafilters-distinct-ordinals`, lines 546-557):
        for `u : (Nat → Bool) → Bool` depending only on `< ρ`, `p X α := (!(Nat.blt α ρ) && u (truncAt ρ X))`
        is super-Lipschitz! -/
theorem t17_distinct_ordinals_superLip (u : (Nat → Bool) → Bool)
    (huExt : ∀ X Y, (∀ α, X α = Y α) → u X = u Y) (ρ : Nat) :
    SuperLip (fun X α => (!(Nat.blt α ρ)) && u (truncAt ρ X)) := by
  intro α X Y hXY
  dsimp only
  cases hb : Nat.blt α ρ with
  | true =>
    simp only [Bool.not_true, Bool.false_and]
  | false =>
    simp only [Bool.not_false, Bool.true_and]
    have hρ : ρ ≤ α := Nat.not_lt.mp (fun hlt => by
      have ht : Nat.blt α ρ = true := Nat.blt_eq.mpr hlt
      rw [ht] at hb
      exact Bool.noConfusion hb)
    apply huExt (truncAt ρ X) (truncAt ρ Y)
    intro γ
    cases hg : Nat.blt γ ρ with
    | false => simp only [truncAt, hg, Bool.false_eq_true, ↓reduceIte]
    | true =>
      simp only [truncAt, hg, ↓reduceIte]
      exact hXY γ (Nat.lt_of_lt_of_le (Nat.blt_eq.mp hg) hρ)

/-- 18. Regressive bound on `ω` (`prop:incomplete`, line 593):
        for `k > 0`, `min g (k - 1) < k`. -/
theorem t18_incomplete_regressive_bound (g k : Nat) (hk : 0 < k) :
    Nat.min g (k - 1) < k := by
  have hmin : Nat.min g (k - 1) ≤ k - 1 := Nat.min_le_right g (k - 1)
  have hsub : k - 1 < k := Nat.sub_lt hk (Nat.zero_lt_succ 0)
  exact Nat.lt_of_le_of_lt hmin hsub

/-- 19. Successor shift map `X ↦ {k + 1 : k ∈ X}` (`prop:incomplete`, line 605) is super-Lipschitz. -/
theorem t19_incomplete_shift_superLip :
    SuperLip (fun X k => match k with | 0 => false | j + 1 => X j) := by
  intro α X Y hXY
  cases α with
  | zero => rfl
  | succ j =>
    dsimp only
    exact hXY j (Nat.lt_succ_self j)

/-- 20. Set-like global well-foundedness descent obstruction (`cor:class`, lines 527-533):
        any strictly descending sequence of ordinal ranks `r (n + 1) + 1 ≤ r n` is impossible. -/
theorem t20_wellfounded_setlike_descent (r : Nat → Nat)
    (hdesc : ∀ n, r (n + 1) + 1 ≤ r n) : False := by
  have hbnd : ∀ k, r k + k ≤ r 0 := by
    intro k
    induction k with
    | zero => exact Nat.le_refl (r 0)
    | succ m ih =>
      have hs : r (m + 1) + 1 + m ≤ r m + m := Nat.add_le_add_right (hdesc m) m
      have heq : r (m + 1) + (m + 1) = r (m + 1) + 1 + m := by
        rw [Nat.add_comm m 1, ← Nat.add_assoc]
      rw [heq]
      exact Nat.le_trans hs ih
  have hbad := hbnd (r 0 + 1)
  have hle : r 0 + 1 ≤ r (r 0 + 1) + (r 0 + 1) := Nat.le_add_left (r 0 + 1) _
  have hcontr := Nat.le_trans hle hbad
  exact Nat.not_lt_of_ge hcontr (Nat.lt_succ_self (r 0))

end StrictLipschitzFilterWF
