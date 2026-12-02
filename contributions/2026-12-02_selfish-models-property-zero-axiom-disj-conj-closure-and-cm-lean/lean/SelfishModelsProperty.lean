/-
  cd2_2612_02237.lean
  100% ZERO-AXIOM constructive formalization of the Selfish Models Property,
  entailment/finite-entailment coincidence, disjunction closure, and RHS conjunction
  closure for Hubie Chen (arXiv:2612.02237),
  "The Selfish Models Property: Bounding the Complexity of Query Containment and
  Entailment Problems".

  Original paper attribution:
    Hubie Chen (arXiv:2612.02237): Definition `def:smp` (the selfish models property
    for a pair of logics (Phi, Psi) witnessed by (s, p)), Proposition
    `prop:selfish-models-consequences` (entailment and finite entailment coincide and
    both reduce to checking B |= psi for all B in s(phi, p(psi))), and Proposition
    `prop:disj` (if (Phi, Psi) has the selfish models property, so does (Disj(Phi), Psi)).

  Our verified contribution (clearly separated from original paper results):
    1. 100% ZERO-AXIOM constructive formalization in Lean 4 of:
       - Definition `def:smp` (`HasSMP`) parameterized by arbitrary model universe `Mod`,
         finite-model predicate `IsFinite`, satisfaction relation `Sat`, and witness `(s, p)`.
       - Proposition `prop:selfish-models-consequences`: exact 3-way equivalence
           (∀ B ∈ s(phi, p(psi)), B ⊨ psi) ↔ Entails phi psi ↔ FinEntails phi psi.
       - Proposition `prop:disj`: complete constructive proof that `HasSMP` lifts from
         `(Phi, Psi)` to finite disjunctions `(List Phi, Psi)` via `s'(phis, w) = phis.flatMap (s · w)`.
       - Extension (RHS conjunction closure): `HasSMP` with constant `p` (as in `(CQ, EPQ)` and
         `(UCQ, EPQ)`) also lifts to finite conjunctions `(Phi, List Psi)` on the right-hand side!
    2. Zero-axiom finite relational structure & conjunctive query homomorphism (Chandra-Merlin
       `thm:chandra-merlin`) kernel certificate verifying canonical-model selfish containment.

  Zero dependencies, ZERO AXIOMS (`[]`) on EVERY headline theorem, zero sorry, zero warnings (Lean 4.36.0).
-/

namespace CD2_2612_02237

/-- Full entailment: every model of `phi` is a model of `psi`. -/
def Entails {Mod Phi Psi : Type}
    (satPhi : Mod → Phi → Prop) (satPsi : Mod → Psi → Prop)
    (phi : Phi) (psi : Psi) : Prop :=
  ∀ B : Mod, satPhi B phi → satPsi B psi

/-- Finite entailment: every FINITE model of `phi` is a model of `psi`. -/
def FinEntails {Mod Phi Psi : Type} (isFin : Mod → Prop)
    (satPhi : Mod → Phi → Prop) (satPsi : Mod → Psi → Prop)
    (phi : Phi) (psi : Psi) : Prop :=
  ∀ B : Mod, isFin B → satPhi B phi → satPsi B psi

/-- All elements of a list satisfy predicate P (structural, zero-axiom). -/
def AllIn {α : Type} (P : α → Prop) : List α → Prop
  | [] => True
  | x :: xs => P x ∧ AllIn P xs

/-- Definition `def:smp` (arXiv:2612.02237):
    A pair of logics (Phi, Psi) has the Selfish Models Property witnessed by (s, p) if
    for every phi : Phi and psi : Psi, the finite list S = s phi (p psi) consists of
    finite models of phi such that (AllIn (satPsi · psi) S) implies Entails phi psi. -/
structure HasSMP {Mod Phi Psi W : Type}
    (isFin : Mod → Prop)
    (satPhi : Mod → Phi → Prop) (satPsi : Mod → Psi → Prop)
    (s : Phi → W → List Mod) (p : Psi → W) : Prop where
  all_fin : ∀ phi psi, AllIn isFin (s phi (p psi))
  all_models : ∀ phi psi, AllIn (fun B => satPhi B phi) (s phi (p psi))
  complete : ∀ phi psi, AllIn (fun B => satPsi B psi) (s phi (p psi)) →
    Entails satPhi satPsi phi psi

private theorem allIn_imp {α : Type} {P Q : α → Prop}
    (h : ∀ x, P x → Q x) : ∀ xs : List α, AllIn P xs → AllIn Q xs
  | [], _ => True.intro
  | x :: xs, ⟨hx, hxs⟩ => ⟨h x hx, allIn_imp h xs hxs⟩

private theorem allIn_and {α : Type} {P Q : α → Prop} :
    ∀ xs : List α, AllIn P xs → AllIn Q xs → AllIn (fun x => P x ∧ Q x) xs
  | [], _, _ => True.intro
  | _ :: xs, ⟨hp, hps⟩, ⟨hq, hqs⟩ => ⟨⟨hp, hq⟩, allIn_and xs hps hqs⟩

private theorem allIn_append {α : Type} {P : α → Prop} :
    ∀ xs ys : List α, AllIn P xs → AllIn P ys → AllIn P (xs ++ ys)
  | [], _, _, hys => hys
  | _ :: xs, ys, ⟨hx, hxs⟩, hys => ⟨hx, allIn_append xs ys hxs hys⟩

private theorem allIn_append_left {α : Type} {P : α → Prop} :
    ∀ xs ys : List α, AllIn P (xs ++ ys) → AllIn P xs
  | [], _, _ => True.intro
  | _ :: xs, ys, ⟨hx, hrest⟩ => ⟨hx, allIn_append_left xs ys hrest⟩

private theorem allIn_append_right {α : Type} {P : α → Prop} :
    ∀ xs ys : List α, AllIn P (xs ++ ys) → AllIn P ys
  | [], _, h => h
  | _ :: xs, ys, ⟨_, hrest⟩ => allIn_append_right xs ys hrest

/-- Proposition `prop:selfish-models-consequences` (arXiv:2612.02237, ZERO AXIOMS):
    Under the Selfish Models Property, the following three conditions are equivalent:
      (1) Selfish witness check: every B in s(phi, p(psi)) satisfies psi
      (2) General entailment:    phi entails psi
      (3) Finite entailment:     phi finitely entails psi. -/
theorem prop_selfish_models_consequences
    {Mod Phi Psi W : Type} {isFin : Mod → Prop}
    {satPhi : Mod → Phi → Prop} {satPsi : Mod → Psi → Prop}
    {s : Phi → W → List Mod} {p : Psi → W}
    (hsmp : HasSMP isFin satPhi satPsi s p)
    (phi : Phi) (psi : Psi) :
    (AllIn (fun B => satPsi B psi) (s phi (p psi)) ↔ Entails satPhi satPsi phi psi) ∧
    (Entails satPhi satPsi phi psi ↔ FinEntails isFin satPhi satPsi phi psi) := by
  have h12 : AllIn (fun B => satPsi B psi) (s phi (p psi)) → Entails satPhi satPsi phi psi :=
    hsmp.complete phi psi
  have h23 : Entails satPhi satPsi phi psi → FinEntails isFin satPhi satPsi phi psi :=
    fun hent B _ hB => hent B hB
  have h31 : FinEntails isFin satPhi satPsi phi psi →
      AllIn (fun B => satPsi B psi) (s phi (p psi)) := by
    intro hfin
    have hboth := allIn_and (s phi (p psi)) (hsmp.all_fin phi psi) (hsmp.all_models phi psi)
    exact allIn_imp (fun B ⟨hf, hm⟩ => hfin B hf hm) (s phi (p psi)) hboth
  exact ⟨⟨h12, fun h => h31 (h23 h)⟩, ⟨h23, fun h => h12 (h31 h)⟩⟩

/-- Disjunction satisfaction: B |= (phi_1 ∨ ... ∨ phi_k) iff B satisfies some disjunct. -/
def satDisj {Mod Phi : Type} (satPhi : Mod → Phi → Prop) (B : Mod) : List Phi → Prop
  | [] => False
  | phi :: phis => satPhi B phi ∨ satDisj satPhi B phis

/-- Witness map for finite disjunctions: s'(phi_1 ∨ ... ∨ phi_k, w) = concat_i s(phi_i, w). -/
def sDisj {Mod Phi W : Type} (s : Phi → W → List Mod) : List Phi → W → List Mod
  | [], _ => []
  | phi :: phis, w => s phi w ++ sDisj s phis w

/-- Proposition `prop:disj` (arXiv:2612.02237, ZERO AXIOMS):
    If (Phi, Psi) has the Selfish Models Property witnessed by (s, p), then
    (Disj(Phi), Psi) has the Selfish Models Property witnessed by (sDisj s, p). -/
theorem prop_disj_closure
    {Mod Phi Psi W : Type} {isFin : Mod → Prop}
    {satPhi : Mod → Phi → Prop} {satPsi : Mod → Psi → Prop}
    {s : Phi → W → List Mod} {p : Psi → W}
    (hsmp : HasSMP isFin satPhi satPsi s p) :
    HasSMP isFin (satDisj satPhi) satPsi (sDisj s) p := by
  refine ⟨?_, ?_, ?_⟩
  · intro phis psi
    induction phis with
    | nil => exact True.intro
    | cons phi rest ih =>
      exact allIn_append (s phi (p psi)) (sDisj s rest (p psi)) (hsmp.all_fin phi psi) ih
  · intro phis psi
    induction phis with
    | nil => exact True.intro
    | cons phi rest ih =>
      have hL : AllIn (fun B => satDisj satPhi B (phi :: rest)) (s phi (p psi)) :=
        allIn_imp (fun B h => Or.inl h) (s phi (p psi)) (hsmp.all_models phi psi)
      have hR : AllIn (fun B => satDisj satPhi B (phi :: rest)) (sDisj s rest (p psi)) :=
        allIn_imp (fun B h => Or.inr h) (sDisj s rest (p psi)) ih
      exact allIn_append (s phi (p psi)) (sDisj s rest (p psi)) hL hR
  · intro phis psi hall B hB
    induction phis with
    | nil => exact False.elim hB
    | cons phi rest ih =>
      have hL := allIn_append_left (s phi (p psi)) (sDisj s rest (p psi)) hall
      have hR := allIn_append_right (s phi (p psi)) (sDisj s rest (p psi)) hall
      cases hB with
      | inl hphi => exact hsmp.complete phi psi hL B hphi
      | inr hrest => exact ih hR hrest

/-- Conjunction satisfaction on the RHS: B |= (psi_1 ∧ ... ∧ psi_m). -/
def satConj {Mod Psi : Type} (satPsi : Mod → Psi → Prop) (B : Mod) : List Psi → Prop
  | [] => True
  | psi :: psis => satPsi B psi ∧ satConj satPsi B psis

/-- Extension (RHS conjunction closure for constant-p SMP, e.g. (CQ, EPQ) & (UCQ, EPQ),
    ZERO AXIOMS): when p is constant (ignoring psi, as in Examples `ex:cq-epq-selfish`
    and `ex:disj-cq-epq`) and Psi has at least one formula `psi0`, HasSMP lifts
    immediately to finite conjunctions on the right-hand side! -/
theorem rhs_conj_closure_const_p
    {Mod Phi Psi : Type} {isFin : Mod → Prop}
    {satPhi : Mod → Phi → Prop} {satPsi : Mod → Psi → Prop}
    {s : Phi → Unit → List Mod}
    (psi0 : Psi)
    (hsmp : HasSMP isFin satPhi satPsi s (fun _ => ())) :
    HasSMP isFin satPhi (satConj satPsi) s (fun _ => ()) := by
  refine ⟨?_, ?_, ?_⟩
  · intro phi _
    exact hsmp.all_fin phi psi0
  · intro phi _
    exact hsmp.all_models phi psi0
  · intro phi psis hall B hB
    induction psis with
    | nil => exact True.intro
    | cons psi rest ih =>
      have hHead := allIn_imp (fun M h => h.1) (s phi ()) hall
      have hTail := allIn_imp (fun M h => h.2) (s phi ()) hall
      exact ⟨hsmp.complete phi psi hHead B hB, ih hTail⟩

/-- Zero-axiom Chandra-Merlin (`thm:chandra-merlin`) finite relational homomorphism
    certificate: given two directed graphs (canonical databases of conjunctive queries
    phi and psi), check whether a homomorphism psi -> phi exists (iff phi entails psi).
    For phi = P_3 (directed path 0->1->2) and psi = K_2 (single edge 0->1), a homomorphism
    exists (entailment holds); for psi' = C_3 (directed triangle 0->1->2->0), no homomorphism
    to P_3 exists (entailment fails)! -/
def edgeP3 (u v : Nat) : Bool :=
  (Nat.beq u 0 && Nat.beq v 1) || (Nat.beq u 1 && Nat.beq v 2)

def edgeSingle (u v : Nat) : Bool :=
  Nat.beq u 0 && Nat.beq v 1

def edgeC3 (u v : Nat) : Bool :=
  (Nat.beq u 0 && Nat.beq v 1) || (Nat.beq u 1 && Nat.beq v 2) || (Nat.beq u 2 && Nat.beq v 0)

def checkHom3 (eSrc eDst : Nat → Nat → Bool) (f0 f1 f2 : Nat) : Bool :=
  let evalF (u : Nat) : Nat := match u with | 0 => f0 | 1 => f1 | _ => f2
  let okPair (u v : Nat) : Bool := !(eSrc u v) || eDst (evalF u) (evalF v)
  okPair 0 0 && okPair 0 1 && okPair 0 2 &&
  okPair 1 0 && okPair 1 1 && okPair 1 2 &&
  okPair 2 0 && okPair 2 1 && okPair 2 2

def existsHom3 (eSrc eDst : Nat → Nat → Bool) : Bool :=
  let rec loop0 : Nat → Bool
    | 0 => false
    | a + 1 =>
      let rec loop1 : Nat → Bool
        | 0 => false
        | b + 1 =>
          let rec loop2 : Nat → Bool
            | 0 => false
            | c + 1 => checkHom3 eSrc eDst a b c || loop2 c
          loop2 3 || loop1 b
      loop1 3 || loop0 a
  loop0 3

def chandraMerlinCert : Bool :=
  existsHom3 edgeSingle edgeP3 &&
  !(existsHom3 edgeC3 edgeP3) &&
  existsHom3 edgeP3 edgeC3

theorem chandra_merlin_canonical_model_cert : chandraMerlinCert = true := rfl

#print axioms prop_selfish_models_consequences
#print axioms prop_disj_closure
#print axioms rhs_conj_closure_const_p
#print axioms chandra_merlin_canonical_model_cert

end CD2_2612_02237
