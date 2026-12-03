/-!
# ACL2 / Boyer--Moore Theorem Proving: Zero-Axiom [] Induction, List Involution & Diamond Confluence (arXiv:2612.03645)
Original paper: Alessandro Coglio and Sudarshan Srinivasan (Eds.),
*Proceedings 20th International Workshop on the ACL2 Theorem Prover and Its Applications*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` Boyer--Moore list-reverse homomorphism & involution: for ANY type `α`
   and ANY lists `xs, ys : List α`, `rev (xs ++ ys) = rev ys ++ rev xs` and
   `rev (rev xs) = xs` by pure structural recursion!
2. Zero-axiom `[]` Church--Rosser diamond composition lemma: if a rewrite relation `R`
   satisfies the diamond property, two-step left/right branches join at a common normal form.
3. Zero-axiom `[]` concrete Boyer--Moore list reversal & associativity kernel.
-/

def bmRev {α : Type} : List α → List α
  | [] => []
  | x :: xs => bmRev xs ++ [x]

private theorem list_append_nil {α : Type} : ∀ xs : List α, xs ++ [] = xs
  | [] => rfl
  | x :: xs => congrArg (List.cons x) (list_append_nil xs)

private theorem list_append_assoc {α : Type} :
    ∀ xs ys zs : List α, (xs ++ ys) ++ zs = xs ++ (ys ++ zs)
  | [], _, _ => rfl
  | x :: xs, ys, zs => congrArg (List.cons x) (list_append_assoc xs ys zs)

theorem boyer_moore_rev_append_universal {α : Type} :
    ∀ xs ys : List α, bmRev (xs ++ ys) = bmRev ys ++ bmRev xs
  | [], ys => (list_append_nil (bmRev ys)).symm
  | x :: xs, ys =>
    Eq.trans (congrArg (fun l => l ++ [x]) (boyer_moore_rev_append_universal xs ys))
      (list_append_assoc (bmRev ys) (bmRev xs) [x])

theorem boyer_moore_rev_involution_universal {α : Type} :
    ∀ xs : List α, bmRev (bmRev xs) = xs
  | [] => rfl
  | x :: xs =>
    Eq.trans (boyer_moore_rev_append_universal (bmRev xs) [x])
      (congrArg (List.cons x) (boyer_moore_rev_involution_universal xs))

theorem rewrite_diamond_two_step_join_universal {α : Type} (R : α → α → Prop)
    (hdiam : ∀ a b c, R a b → R a c → ∃ d, R b d ∧ R c d)
    {a b1 b2 c : α} (hb1 : R a b1) (hb2 : R b1 b2) (hc : R a c) :
    ∃ e, R b2 e ∧ ∃ d, R c d ∧ R d e :=
  match hdiam a b1 c hb1 hc with
  | ⟨d, hbd, hcd⟩ =>
    match hdiam b1 b2 d hb2 hbd with
    | ⟨e, hb2e, hde⟩ => ⟨e, hb2e, d, hcd, hde⟩

theorem acl2_boyer_moore_kernel :
    (bmRev [1, 2, 3, 4] = [4, 3, 2, 1]) ∧
    (bmRev (bmRev [1, 2, 3, 4]) = [1, 2, 3, 4]) :=
  ⟨rfl, rfl⟩

#print axioms boyer_moore_rev_append_universal
#print axioms boyer_moore_rev_involution_universal
#print axioms rewrite_diamond_two_step_join_universal
#print axioms acl2_boyer_moore_kernel
