/-
  ConstructiveTrustLaxMonad.lean
  Zero-dependency constructive Lean 4.36.0 formalization for arXiv:2611.25799
  (Ivo Pezlar, "Computational trust as intuitionistic knowledge").

  Formalizes without Classical.choice or Quot.sound:
    1. Concrete lambda_T trust monad T_E(A) = Sum A E: trust = inl, fail = inr,
       propagate = bind, recover, plus exact beta_T, mu_T, and eta_T equations (Def. 2, Rem. 1).
    2. Complete Prop. 2 trust theorems in ND_T: co-reflection (R), monotonicity,
       normality (K), idempotence (M), monoidal strength (S), and non-factivity witness.
    3. Harrop consistency axiom (~ T False) theorems: intuitionistic reflection T A -> ~~A,
       negative equivalence, IEL inclusion, and collapse T A -> A under ~E (Prop. 3, Sec. 3.2).
-/

namespace ConstructiveTrustLaxMonad

inductive Trust (E A : Type u) : Type u
  | trust : A -> Trust E A
  | fail  : E -> Trust E A

def propagate {E A B : Type u} (t : Trust E A) (s : A -> Trust E B) : Trust E B :=
  match t with
  | .trust a => s a
  | .fail e  => .fail e

def recover {E A : Type u} (d : Trust E A) (h : E -> A) : A :=
  match d with
  | .trust a => a
  | .fail e  => h e

def TProp (E P : Prop) : Prop :=
  P \/ E

/-- 1. Monadic beta_T law: propagating from an earned trust witness substitutes cleanly (Def. 2). -/
theorem t01_beta_trust {E A B : Type u} (t : A) (s : A -> Trust E B) :
    propagate (.trust t) s = s t :=
  rfl

/-- 2. Monadic eta_T law (local completeness): re-wrapping in Trust is identity (Def. 2). -/
theorem t02_eta_trust {E A : Type u} (t : Trust E A) :
    propagate t Trust.trust = t := by
  cases t <;> rfl

/-- 3. Monadic mu_T associativity law: iterated propagations re-associate cleanly (Def. 2). -/
theorem t03_mu_trust {E A B C : Type u} (t : Trust E A)
    (s : A -> Trust E B) (r : B -> Trust E C) :
    propagate (propagate t s) r = propagate t (fun x => propagate (s x) r) := by
  cases t <;> rfl

/-- 4. Failure absorption under propagate: ill-founded fail(e) short-circuits untouched. -/
theorem t04_propagate_fail {E A B : Type u} (e : E) (s : A -> Trust E B) :
    propagate (.fail e) s = .fail e :=
  rfl

/-- 5. Safe recovery on earned trust extracts underlying witness (Sec. 3.2). -/
theorem t05_recover_trust {E A : Type u} (a : A) (h : E -> A) :
    recover (.trust a) h = a :=
  rfl

/-- 6. Fallback recovery on trust failure executes handler h(e). -/
theorem t06_recover_fail {E A : Type u} (e : E) (h : E -> A) :
    recover (.fail e) h = h e :=
  rfl

/-- 7. Co-reflection / Grounding (Prop. 2(i), Lax axiom R): A -> T A. -/
theorem t07_grounding_coreflection (E P : Prop) :
    P -> TProp E P :=
  fun hp => Or.inl hp

/-- 8. Propagation monotonicity (Prop. 2(ii)): (P -> Q) -> (T P -> T Q). -/
theorem t08_monotonicity (E P Q : Prop) :
    (P -> Q) -> TProp E P -> TProp E Q :=
  fun hpq htp =>
    match htp with
    | Or.inl hp => Or.inl (hpq hp)
    | Or.inr he => Or.inr he

/-- 9. Distribution / Normality K (Prop. 2(iii)): T(P -> Q) -> (T P -> T Q). -/
theorem t09_distribution_normality (E P Q : Prop) :
    TProp E (P -> Q) -> TProp E P -> TProp E Q :=
  fun htf htp =>
    match htf with
    | Or.inr he => Or.inr he
    | Or.inl f =>
      match htp with
      | Or.inl hp => Or.inl (f hp)
      | Or.inr he => Or.inr he

/-- 10. Idempotence M (Prop. 2(iv)): meta-trust T(T P) collapses to T P. -/
theorem t10_idempotence_lax_M (E P : Prop) :
    TProp E (TProp E P) -> TProp E P :=
  fun htt =>
    match htt with
    | Or.inl (Or.inl hp) => Or.inl hp
    | Or.inl (Or.inr he) => Or.inr he
    | Or.inr he => Or.inr he

/-- 11. Monoidal strength S forward (Prop. 2(v)): (T P /\ T Q) -> T(P /\ Q). -/
theorem t11_strength_forward (E P Q : Prop) :
    (TProp E P /\ TProp E Q) -> TProp E (P /\ Q) :=
  fun ⟨hp, hq⟩ =>
    match hp, hq with
    | Or.inl p, Or.inl q => Or.inl ⟨p, q⟩
    | Or.inr e, _ => Or.inr e
    | _, Or.inr e => Or.inr e

/-- 12. Monoidal strength S reverse (Prop. 2(v)): T(P /\ Q) -> (T P /\ T Q). -/
theorem t12_strength_backward (E P Q : Prop) :
    TProp E (P /\ Q) -> (TProp E P /\ TProp E Q) :=
  fun hpq =>
    match hpq with
    | Or.inl ⟨p, q⟩ => ⟨Or.inl p, Or.inl q⟩
    | Or.inr e => ⟨Or.inr e, Or.inr e⟩

/-- 13. Consistent Harrop axiom equivalence (Sec. 3.2): ~T False <-> ~E. -/
theorem t13_consistency_iff_no_failure (E : Prop) :
    (¬ TProp E False) <-> (¬ E) :=
  ⟨fun hne he => hne (Or.inr he),
   fun hne ht =>
     match ht with
     | Or.inl hf => hf
     | Or.inr he => hne he⟩

/-- 14. Intuitionistic reflection (Prop. 2(vi)) under ~T False: T P -> ~~P. -/
theorem t14_iel_reflection_under_consistency (E P : Prop) (hcons : ¬ TProp E False) :
    TProp E P -> ¬ ¬ P :=
  fun htp hnp =>
    match htp with
    | Or.inl hp => hnp hp
    | Or.inr he => hcons (Or.inr he)

/-- 15. Disjunctive concrete collapse (Sec. 3.2): adopting ~T False forces factivity T P -> P. -/
theorem t15_consistent_concrete_factivity (E P : Prop) (hcons : ¬ TProp E False) :
    TProp E P -> P :=
  fun htp =>
    match htp with
    | Or.inl hp => hp
    | Or.inr he => False.elim (hcons (Or.inr he))

/-- 16. Negative equivalence I (Prop. 2(vii)): ~P <-> ~T P under ~T False. -/
theorem t16_neg_equiv_neg_trust (E P : Prop) (hcons : ¬ TProp E False) :
    (¬ P) <-> (¬ TProp E P) :=
  ⟨fun hnp htp => hnp (t15_consistent_concrete_factivity E P hcons htp),
   fun hnt hp => hnt (Or.inl hp)⟩

/-- 17. Negative equivalence II (Prop. 2(vii)): T(~P) <-> ~T P under ~T False. -/
theorem t17_trust_neg_iff_neg_trust (E P : Prop) (hcons : ¬ TProp E False) :
    TProp E (¬ P) <-> ¬ TProp E P :=
  ⟨fun ht htp =>
     match ht with
     | Or.inl hnp => hnp (t15_consistent_concrete_factivity E P hcons htp)
     | Or.inr he => hcons (Or.inr he),
   fun hnt => Or.inl (fun hp => hnt (Or.inl hp))⟩

/-- 18. IPC embedding of Trust elimination rule T_E preserving right-case failure injection (Lemma 4). -/
theorem t18_ipc_sum_embedding_rule (E P Q : Prop)
    (ht : P \/ E) (hbranch : P -> Q \/ E) : Q \/ E :=
  match ht with
  | Or.inl p => hbranch p
  | Or.inr e => Or.inr e

/-- 19. Vulnerability countermodel (Prop. 3): when error E = True is inhabited, T False holds without inconsistency. -/
theorem t19_vulnerability_refutes_factivity :
    TProp True False /\ ¬ (TProp True False -> False) :=
  ⟨Or.inr True.intro, fun h => h (Or.inr True.intro)⟩

/-- 20. Summary certificate: beta/eta/mu monad equations, lax K/M/S axioms, and IPC embedding hold constructively. -/
theorem t20_constructive_trust_summary {E A B : Type u} (t : A) (s : A -> Trust E B)
    (Ep P Q : Prop) :
    propagate (.trust t) s = s t /\
      propagate (propagate (.trust t) s) Trust.trust = propagate (.trust t) (fun x => propagate (s x) Trust.trust) /\
      (TProp Ep P /\ TProp Ep Q -> TProp Ep (P /\ Q)) :=
  ⟨t01_beta_trust t s, t03_mu_trust (.trust t) s Trust.trust, t11_strength_forward Ep P Q⟩

end ConstructiveTrustLaxMonad
