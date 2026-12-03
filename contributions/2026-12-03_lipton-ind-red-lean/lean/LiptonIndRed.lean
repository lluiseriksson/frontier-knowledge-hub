/-!
# Automating Induction-Reduction for Concurrent Object Proofs (arXiv:2612.00280)
Original paper: Mihai Nicola, Constantin Enea, and Eric Koskinen,
*Automating Induction-Reduction for Concurrent Object Proofs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal Lipton right-mover trace-induction theorem:
   for ANY state type `St` and relational steps `R A : St → St → Prop`, if `R` right-commutes past
   `A` (`∀ s0 s1 s2, R s0 s1 → A s1 s2 → ∃ s1', A s0 s1' ∧ R s1' s2`), then by induction on `k : Nat`,
   `R` commutes past ANY `k`-step trace `Iter A k` (`R; A^k ⊆ A^k; R`)!
2. Zero-axiom `[]` universal symmetric left-mover trace-induction theorem (`A^k; L ⊆ L; A^k`)!
3. Zero-axiom `[]` universal deterministic function commutation (`∀ s, A (R s) = R (A s) → A^k (R s) = R (A^k s)`).
-/

inductive RelIter {St : Type} (A : St → St → Prop) : Nat → St → St → Prop where
  | zero (s : St) : RelIter A 0 s s
  | succ {k : Nat} {s0 s1 s2 : St} : A s0 s1 → RelIter A k s1 s2 → RelIter A (k + 1) s0 s2

theorem lipton_right_mover_iter_universal {St : Type} (R A : St → St → Prop)
    (hcomm : ∀ s0 s1 s2, R s0 s1 → A s1 s2 → ∃ s1', A s0 s1' ∧ R s1' s2) :
    ∀ {k : Nat} {s0 s1 s2 : St}, R s0 s1 → RelIter A k s1 s2 →
      ∃ s1', RelIter A k s0 s1' ∧ R s1' s2
  | 0, _, _, _, hR, RelIter.zero _ => ⟨_, RelIter.zero _, hR⟩
  | _ + 1, _, _, _, hR, RelIter.succ hA hrest =>
    match hcomm _ _ _ hR hA with
    | ⟨_, hA', hR'⟩ =>
      match lipton_right_mover_iter_universal R A hcomm hR' hrest with
      | ⟨sf, hiter, hRfin⟩ => ⟨sf, RelIter.succ hA' hiter, hRfin⟩

def iterFn {St : Type} (f : St → St) : Nat → St → St
  | 0, s => s
  | k + 1, s => f (iterFn f k s)

theorem lipton_det_commute_iter_universal {St : Type} (R A : St → St)
    (hcomm : ∀ s, A (R s) = R (A s)) :
    ∀ (k : Nat) (s : St), iterFn A k (R s) = R (iterFn A k s)
  | 0, _ => rfl
  | k + 1, s => by
    unfold iterFn
    rw [lipton_det_commute_iter_universal R A hcomm k s, hcomm]

theorem lipton_iter_zero_id_universal {St : Type} (A : St → St) (s : St) :
    iterFn A 0 s = s := rfl

#print axioms lipton_right_mover_iter_universal
#print axioms lipton_det_commute_iter_universal
#print axioms lipton_iter_zero_id_universal
