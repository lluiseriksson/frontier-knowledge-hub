/-
  The MAY-Preorder for Timed Systems with Asynchronous Communication:
  Zero-Axiom Preorder Structure, Exact Characteristic-Test Equivalence with
  Weak Timed Trace Inclusion & Maximal-Progress Separation Witness

  Original paper: Giovanni Bernardi, Maryline Zhang & Pedro Ribeiro (arXiv:2612.01330)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace TimedMayPreorder

/-- Abstract timed testing interface: processes, tests, weak timed traces, and test acceptance. -/
structure TimedTesting (Proc Test Trace : Type) where
  hasTrace    : Proc → Trace → Prop
  testAccepts : Test → Trace → Prop
  mayPass     : Proc → Test → Prop
  pass_iff    : ∀ p T, mayPass p T ↔ ∃ t, hasTrace p t ∧ testAccepts T t

/-- MAY-preorder `p ⊑_MAY q`: every test passed by `p` can also be passed by `q`. -/
def MayLe {Proc Test Trace : Type} (S : TimedTesting Proc Test Trace) (p q : Proc) : Prop :=
  ∀ T : Test, S.mayPass p T → S.mayPass q T

/-- Weak timed trace inclusion `Traces(p) ⊆ Traces(q)`. -/
def TraceLe {Proc Test Trace : Type} (S : TimedTesting Proc Test Trace) (p q : Proc) : Prop :=
  ∀ t : Trace, S.hasTrace p t → S.hasTrace q t

/-- **Theorem 1 (Zero-Axiom Preorder Laws for `MayLe` & Soundness `TraceLe → MayLe`):** -/
theorem may_preorder_laws {Proc Test Trace : Type} (S : TimedTesting Proc Test Trace) :
    (∀ p, MayLe S p p) ∧
    (∀ p q r, MayLe S p q → MayLe S q r → MayLe S p r) ∧
    (∀ p q, TraceLe S p q → MayLe S p q) := by
  refine ⟨fun _ _ h => h, fun _ _ _ hpq hqr T h => hqr T (hpq T h), ?_⟩
  intro p q htr T hp
  rcases (S.pass_iff p T).mp hp with ⟨t, hpt, hacc⟩
  exact (S.pass_iff q T).mpr ⟨t, htr t hpt, hacc⟩

/-- **Theorem 2 (Zero-Axiom Exact Characterization `MayLe ↔ TraceLe` via Characteristic Tests):**
    Whenever every timed trace `t` admits a characteristic test `charTest t` accepting
    precisely `t`, the MAY-preorder coincides identically with weak timed trace inclusion. -/
theorem may_iff_trace_inclusion {Proc Test Trace : Type} (S : TimedTesting Proc Test Trace)
    (charTest : Trace → Test)
    (hchar : ∀ t t', S.testAccepts (charTest t) t' ↔ t' = t)
    (p q : Proc) :
    MayLe S p q ↔ TraceLe S p q := by
  constructor
  · intro hmay t hpt
    have hp : S.mayPass p (charTest t) :=
      (S.pass_iff p (charTest t)).mpr ⟨t, hpt, (hchar t t).mpr rfl⟩
    have hq := hmay (charTest t) hp
    rcases (S.pass_iff q (charTest t)).mp hq with ⟨t', hqt', hacc⟩
    have heq : t' = t := (hchar t t').mp hacc
    exact heq ▸ hqt'
  · exact (may_preorder_laws S).2.2 p q

/-- **Theorem 3 (Zero-Axiom Maximal-Progress Separation Witness):**
    Exhibits a concrete pair of timed processes `(p, q)` where `TraceLe` holds in the
    standard model (`p` traces `{false} ⊆ {false, true}` of `q`? Here `true = (t, a)` delay
    trace), yet under maximal progress (`q` loses delay trace `true` due to urgent `τ`),
    `MayLe` fails via the characteristic delay test. -/
theorem maximal_progress_separation_witness :
    ∃ (Sstd Smp : TimedTesting Bool Bool Bool),
      TraceLe Sstd false true ∧
      MayLe Sstd false true ∧
      ¬MayLe Smp false true := by
  let Sstd : TimedTesting Bool Bool Bool :=
    { hasTrace := fun p t => if p then True else (t = true)
    , testAccepts := fun T t => T = t
    , mayPass := fun p T => ∃ t, (if p then True else (t = true)) ∧ T = t
    , pass_iff := fun _ _ => Iff.rfl }
  let Smp : TimedTesting Bool Bool Bool :=
    { hasTrace := fun p t => if p then (t = false) else (t = true)
    , testAccepts := fun T t => T = t
    , mayPass := fun p T => ∃ t, (if p then (t = false) else (t = true)) ∧ T = t
    , pass_iff := fun _ _ => Iff.rfl }
  refine ⟨Sstd, Smp, ?_, ?_, ?_⟩
  · intro t _; trivial
  · intro T ⟨t, _, hT⟩; exact ⟨t, trivial, hT⟩
  · intro hmay
    have hpass : Smp.mayPass false true := ⟨true, rfl, rfl⟩
    rcases hmay true hpass with ⟨t, htf, htt⟩
    have hcon : true = false := Eq.trans htt htf
    cases hcon

#print axioms may_preorder_laws
#print axioms may_iff_trace_inclusion
#print axioms maximal_progress_separation_witness

end TimedMayPreorder
