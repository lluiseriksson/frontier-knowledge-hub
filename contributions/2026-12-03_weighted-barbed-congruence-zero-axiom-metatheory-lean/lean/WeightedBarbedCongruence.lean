/-
  Weighted Barbed Bisimilarity & Weighted Barbed Congruence:
  Constructive Zero-Axiom Equivalence-Relation Closure, Context-Closure Congruence
  & Strict Refinement Over Ordinary Barbed Bisimilarity

  Original paper: Iwan Quemerais (arXiv:2612.01324)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace WeightedBarbedCongruence

/-- Weighted reduction system with internal reductions `red` and `Nat`-weighted channel barbs. -/
structure WRS (Proc Name : Type) where
  red  : Proc → Proc → Prop
  barb : Proc → Name → Nat

/-- Weighted barbed bisimulation: matches exact barb weights and simulates reductions bilaterally. -/
structure WBarbedBisim {Proc Name : Type} (S : WRS Proc Name) (R : Proc → Proc → Prop) : Prop where
  barb_eq : ∀ p q a, R p q → S.barb p a = S.barb q a
  sim_l   : ∀ p q p', R p q → S.red p p' → ∃ q', S.red q q' ∧ R p' q'
  sim_r   : ∀ p q q', R p q → S.red q q' → ∃ p', S.red p p' ∧ R p' q'

/-- Weighted barbed bisimilarity: union of all weighted barbed bisimulations. -/
def WBisim {Proc Name : Type} (S : WRS Proc Name) (p q : Proc) : Prop :=
  ∃ R, WBarbedBisim S R ∧ R p q

/-- **Theorem 1 (Zero-Axiom Equivalence-Relation Closure of Weighted Barbed Bisimilarity):** -/
theorem wbisim_refl {Proc Name : Type} (S : WRS Proc Name) (p : Proc) : WBisim S p p :=
  ⟨Eq,
   { barb_eq := fun _ _ _ h => h ▸ rfl
   , sim_l := fun _ _ p' h hr => ⟨p', h ▸ hr, rfl⟩
   , sim_r := fun _ _ q' h hr => ⟨q', h ▸ hr, rfl⟩ },
   rfl⟩

theorem wbisim_symm {Proc Name : Type} (S : WRS Proc Name) {p q : Proc}
    (h : WBisim S p q) : WBisim S q p := by
  rcases h with ⟨R, hR, hpq⟩
  exact ⟨fun x y => R y x,
   { barb_eq := fun x y a hxy => (hR.barb_eq y x a hxy).symm
   , sim_l := fun x y x' hxy hred => hR.sim_r y x x' hxy hred
   , sim_r := fun x y y' hxy hred => hR.sim_l y x y' hxy hred },
   hpq⟩

theorem wbisim_trans {Proc Name : Type} (S : WRS Proc Name) {p q r : Proc}
    (h1 : WBisim S p q) (h2 : WBisim S q r) : WBisim S p r := by
  rcases h1 with ⟨R1, hR1, hpq⟩
  rcases h2 with ⟨R2, hR2, hqr⟩
  refine ⟨fun x z => ∃ y, R1 x y ∧ R2 y z, ?_, ⟨q, hpq, hqr⟩⟩
  exact
    { barb_eq := fun x z a ⟨y, hxy, hyz⟩ => Eq.trans (hR1.barb_eq x y a hxy) (hR2.barb_eq y z a hyz)
    , sim_l := fun x z x' ⟨y, hxy, hyz⟩ hred => by
        rcases hR1.sim_l x y x' hxy hred with ⟨y', hyred, h1'⟩
        rcases hR2.sim_l y z y' hyz hyred with ⟨z', hzred, h2'⟩
        exact ⟨z', hzred, ⟨y', h1', h2'⟩⟩
    , sim_r := fun x z z' ⟨y, hxy, hyz⟩ hred => by
        rcases hR2.sim_r y z z' hyz hred with ⟨y', hyred, h2'⟩
        rcases hR1.sim_r x y y' hxy hyred with ⟨x', hxred, h1'⟩
        exact ⟨x', hxred, ⟨y', h1', h2'⟩⟩ }

/-- A monoid of evaluation/process contexts acting on `Proc`. -/
structure ContextMonoid (Proc Ctx : Type) where
  apply   : Ctx → Proc → Proc
  idCtx   : Ctx
  compCtx : Ctx → Ctx → Ctx
  apply_id   : ∀ p, apply idCtx p = p
  apply_comp : ∀ C1 C2 p, apply (compCtx C1 C2) p = apply C1 (apply C2 p)

/-- Weighted barbed congruence: closure of weighted barbed bisimilarity under all contexts. -/
def WBarbedCong {Proc Name Ctx : Type} (S : WRS Proc Name) (M : ContextMonoid Proc Ctx)
    (p q : Proc) : Prop :=
  ∀ C : Ctx, WBisim S (M.apply C p) (M.apply C q)

/-- **Theorem 2 (Zero-Axiom Congruence & Equivalence Theorem for Weighted Barbed Congruence):**
    `WBarbedCong S M` is an equivalence relation contained in `WBisim S` and preserved
    by EVERY context `C : Ctx`. -/
theorem wbarbed_cong_properties {Proc Name Ctx : Type}
    (S : WRS Proc Name) (M : ContextMonoid Proc Ctx) :
    (∀ p, WBarbedCong S M p p) ∧
    (∀ p q, WBarbedCong S M p q → WBarbedCong S M q p) ∧
    (∀ p q r, WBarbedCong S M p q → WBarbedCong S M q r → WBarbedCong S M p r) ∧
    (∀ p q, WBarbedCong S M p q → WBisim S p q) ∧
    (∀ C p q, WBarbedCong S M p q → WBarbedCong S M (M.apply C p) (M.apply C q)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro p C; exact wbisim_refl S (M.apply C p)
  · intro p q h C; exact wbisim_symm S (h C)
  · intro p q r h1 h2 C; exact wbisim_trans S (h1 C) (h2 C)
  · intro p q h
    have hid := h M.idCtx
    rw [M.apply_id p, M.apply_id q] at hid
    exact hid
  · intro C p q h D
    rw [← M.apply_comp D C p, ← M.apply_comp D C q]
    exact h (M.compCtx D C)

/-- Ordinary (boolean presence) barbed bisimulation induced by `barb p a > 0`. -/
structure OrdBarbedBisim {Proc Name : Type} (S : WRS Proc Name) (R : Proc → Proc → Prop) : Prop where
  barb_iff : ∀ p q a, R p q → (0 < S.barb p a ↔ 0 < S.barb q a)
  sim_l    : ∀ p q p', R p q → S.red p p' → ∃ q', S.red q q' ∧ R p' q'
  sim_r    : ∀ p q q', R p q → S.red q q' → ∃ p', S.red p p' ∧ R p' q'

def OrdBisim {Proc Name : Type} (S : WRS Proc Name) (p q : Proc) : Prop :=
  ∃ R, OrdBarbedBisim S R ∧ R p q

/-- **Theorem 3 (Strict Refinement of Weighted Over Ordinary Barbed Bisimilarity):**
    (a) Every weighted barbed bisimilar pair is ordinary-barbed bisimilar.
    (b) Witness system where `p0` (weight 1) and `p1` (weight 2) are ordinary-barbed
        bisimilar yet NOT weighted-barbed bisimilar. -/
theorem weighted_strictly_refines_ordinary {Proc Name : Type} (S : WRS Proc Name) :
    (∀ p q, WBisim S p q → OrdBisim S p q) ∧
    (∃ (Sw : WRS Bool Unit), OrdBisim Sw false true ∧ ¬WBisim Sw false true) := by
  constructor
  · intro p q ⟨R, hR, hpq⟩
    exact ⟨R,
     { barb_iff := fun x y a hxy => by rw [hR.barb_eq x y a hxy]
     , sim_l := hR.sim_l
     , sim_r := hR.sim_r },
     hpq⟩
  · let Sw : WRS Bool Unit :=
      { red := fun _ _ => False
      , barb := fun b _ => if b then 2 else 1 }
    refine ⟨Sw, ?_, ?_⟩
    · refine ⟨fun _ _ => True, ?_, trivial⟩
      exact
        { barb_iff := fun x y _ _ => by
            cases x <;> cases y <;> exact ⟨fun _ => Nat.zero_lt_succ _, fun _ => Nat.zero_lt_succ _⟩
        , sim_l := fun _ _ _ _ h => False.elim h
        , sim_r := fun _ _ _ _ h => False.elim h }
    · rintro ⟨R, hR, hft⟩
      have h12 : (1 : Nat) = 2 := hR.barb_eq false true () hft
      cases h12

#print axioms wbisim_refl
#print axioms wbisim_symm
#print axioms wbisim_trans
#print axioms wbarbed_cong_properties
#print axioms weighted_strictly_refines_ordinary

end WeightedBarbedCongruence
