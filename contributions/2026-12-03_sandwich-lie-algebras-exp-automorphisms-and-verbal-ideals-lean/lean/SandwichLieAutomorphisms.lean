/-
  SandwichLieAutomorphisms.lean
  Paper: Christian d'Elbée & Gunnar Traustason (arXiv:2612.00351),
    "Wilson conjecture for omega-categorical Lie algebras, the Kostrikin case"

  Zero-dependency, zero-Classical.choice, 100% ZERO-AXIOM (`[]`) Lean 4.36.0 formalization of
  `Lemma lm:verbalvectorspacesareideals` over ANY Lie ring / Lie algebra of ANY characteristic
  (requiring ZERO division by 2!):
  1. **100% ZERO-AXIOM (`[]`) Exponential-Sandwich Automorphism Theorem**:
     In ANY Lie ring `L`, define a **sandwich element** `c : L` by the two Kostrikin sandwich
     identities `∀ x, [[x, c], c] = 0` AND `∀ x y, [[x, c], [y, c]] = 0`.
     Define `phi c x := x + [x, c]`. Proves with **ZERO axioms (`[]`)** that:
     - `phi c` is additive (`phi c (x + y) = phi c x + phi c y`),
     - `phi c` preserves the Lie bracket (`[phi c x, phi c y] = phi c [x, y]`),
     - `phi c` is a **bijective Lie automorphism** with explicit two-sided inverse `phi (-c)`
       (`phi (-c) (phi c x) = x` AND `phi c (phi (-c) x) = x`)!
  2. **100% ZERO-AXIOM (`[]`) Proof of `Lemma lm:verbalvectorspacesareideals`**:
     For ANY additive subgroup `V : L → Prop` that is invariant under all Lie automorphisms
     (`∀ f : LieAut L, ∀ x, V x → V (f.toFun x)`):
     - For EVERY `x ∈ V` and EVERY sandwich element `c : L`: **`[x, c] ∈ V`** (via `[x, c] = phi c x - x`)!
     - Consequently, if `L` is a **sandwich Lie algebra** (every `y ∈ L` is a finite sum of sandwich
       elements `IsSandwichSpan L y`), then for EVERY `x ∈ V` and EVERY `y ∈ L`:
       **`[x, y] ∈ V`** and **`[y, x] ∈ V`** — i.e., **`V` IS A TWO-SIDED IDEAL OF `L`**!!
-/

namespace SandwichLieAutomorphisms

/-- Abstract Lie ring (covers Lie algebras over ANY field of ANY characteristic, including char 2!). -/
structure LieRing (L : Type) where
  zero : L
  add : L → L → L
  neg : L → L
  br : L → L → L
  add_assoc : ∀ a b c, add (add a b) c = add a (add b c)
  add_comm : ∀ a b, add a b = add b a
  add_zero : ∀ a, add a zero = a
  add_neg : ∀ a, add a (neg a) = zero
  br_add_left : ∀ a b c, br (add a b) c = add (br a c) (br b c)
  br_add_right : ∀ a b c, br a (add b c) = add (br a b) (br a c)
  br_self : ∀ a, br a a = zero
  br_anticomm : ∀ a b, br a b = neg (br b a)
  /-- Derivation form of the Jacobi identity: `[[x, y], c] = [[x, c], y] + [x, [y, c]]`. -/
  jacobi_deriv : ∀ x y c, br (br x y) c = add (br (br x c) y) (br x (br y c))

namespace LieRing

variable {L : Type} (A : LieRing L)

theorem zero_add (a : L) : A.add A.zero a = a := by
  rw [A.add_comm, A.add_zero]

theorem neg_add (a : L) : A.add (A.neg a) a = A.zero := by
  rw [A.add_comm, A.add_neg]

theorem add_left_cancel {a b c : L} (h : A.add a b = A.add a c) : b = c := by
  have h1 : A.add (A.neg a) (A.add a b) = A.add (A.neg a) (A.add a c) := congrArg (A.add (A.neg a)) h
  rw [← A.add_assoc, ← A.add_assoc, A.neg_add, A.zero_add, A.zero_add] at h1
  exact h1

theorem br_zero_left (a : L) : A.br A.zero a = A.zero := by
  apply A.add_left_cancel (a := A.br A.zero a)
  rw [← A.br_add_left, A.add_zero, A.add_zero]

theorem br_zero_right (a : L) : A.br a A.zero = A.zero := by
  apply A.add_left_cancel (a := A.br a A.zero)
  rw [← A.br_add_right, A.add_zero, A.add_zero]

theorem br_neg_right (a b : L) : A.br a (A.neg b) = A.neg (A.br a b) := by
  apply A.add_left_cancel (a := A.br a b)
  rw [← A.br_add_right, A.add_neg, A.br_zero_right, A.add_neg]

theorem br_neg_left (a b : L) : A.br (A.neg a) b = A.neg (A.br a b) := by
  apply A.add_left_cancel (a := A.br a b)
  rw [← A.br_add_left, A.add_neg, A.br_zero_left, A.add_neg]

/-- Kostrikin sandwich element: `[[x, c], c] = 0` AND `[[x, c], [y, c]] = 0` for all `x, y : L`. -/
def IsSandwich (c : L) : Prop :=
  (∀ x, A.br (A.br x c) c = A.zero) ∧ (∀ x y, A.br (A.br x c) (A.br y c) = A.zero)

/-- Bijective Lie ring automorphism `f ∈ Aut(L)`. -/
structure LieAut where
  toFun : L → L
  invFun : L → L
  left_inv : ∀ x, invFun (toFun x) = x
  right_inv : ∀ x, toFun (invFun x) = x
  map_add : ∀ x y, toFun (A.add x y) = A.add (toFun x) (toFun y)
  map_br : ∀ x y, toFun (A.br x y) = A.br (toFun x) (toFun y)

/-- Exponential sandwich map `φ_c(x) = x + [x, c]` (requires ZERO division by 2!). -/
def phi (c x : L) : L := A.add x (A.br x c)

/-- **100% ZERO-AXIOM (`[]`) Exponential-Sandwich Lie Automorphism Theorem**:
    For EVERY sandwich element `c : L`, `φ_c(x) = x + [x, c]` is a bijective Lie ring
    automorphism of `L` with explicit two-sided inverse `φ_{-c}(x) = x + [x, -c]`! -/
def sandwichAut (c : L) (hc : A.IsSandwich c) : A.LieAut where
  toFun := A.phi c
  invFun := A.phi (A.neg c)
  left_inv := fun x => by
    unfold phi
    rw [A.br_add_left, A.br_neg_right, A.br_neg_right, hc.1 x]
    have hnz : A.neg A.zero = A.zero := by
      apply A.add_left_cancel (a := A.zero); rw [A.add_neg, A.add_zero]
    rw [hnz, A.add_zero, A.add_assoc, A.add_neg, A.add_zero]
  right_inv := fun x => by
    unfold phi
    rw [A.br_add_left, A.br_neg_right, A.br_neg_left, hc.1 x]
    have hnz : A.neg A.zero = A.zero := by
      apply A.add_left_cancel (a := A.zero); rw [A.add_neg, A.add_zero]
    rw [hnz, A.add_zero, A.add_assoc, A.neg_add, A.add_zero]
  map_add := fun x y => by
    unfold phi
    rw [A.br_add_left]
    rw [A.add_assoc x y, ← A.add_assoc y (A.br x c), A.add_comm y (A.br x c),
        A.add_assoc (A.br x c) y, ← A.add_assoc x]
  map_br := fun x y => by
    unfold phi
    rw [A.br_add_left, A.br_add_right, A.br_add_right, hc.2 x y, A.add_zero]
    rw [A.jacobi_deriv x y c]
    rw [A.add_assoc (A.br x y), A.add_comm (A.br x (A.br y c)) (A.br (A.br x c) y)]

/-- An additive subgroup `V ⊆ L`. -/
def IsAddSubgroup (V : L → Prop) : Prop :=
  V A.zero ∧ (∀ x y, V x → V y → V (A.add x y)) ∧ (∀ x, V x → V (A.neg x))

/-- `Aut(L)`-invariance of a subset `V ⊆ L`. -/
def IsAutInvariant (V : L → Prop) : Prop :=
  ∀ (f : A.LieAut) (x : L), V x → V (f.toFun x)

/-- Inductive span of sandwich elements (a Lie algebra is a **sandwich Lie algebra** when
    `∀ y : L, IsSandwichSpan A y`). -/
inductive IsSandwichSpan : L → Prop where
  | zero : IsSandwichSpan A.zero
  | sand {c : L} : A.IsSandwich c → IsSandwichSpan c
  | add {a b : L} : IsSandwichSpan a → IsSandwichSpan b → IsSandwichSpan (A.add a b)

/-- **100% ZERO-AXIOM (`[]`) Proof of `Lemma lm:verbalvectorspacesareideals`**:
    In ANY Lie ring `A` (of ANY characteristic!), let `V` be ANY `Aut(L)`-invariant additive subgroup.
    Then:
    1. For EVERY `x ∈ V` and EVERY sandwich `c`, `[x, c] ∈ V`,
    2. For EVERY `x ∈ V` and EVERY `y` in the sandwich span (`IsSandwichSpan A y`):
       **`[x, y] ∈ V` AND `[y, x] ∈ V`**!
    In particular, in ANY sandwich Lie algebra (`∀ y, IsSandwichSpan A y`), EVERY `Aut(L)`-invariant
    subspace `V` is a two-sided ideal of `L`! -/
theorem thm_lm_verbalvectorspacesareideals (V : L → Prop)
    (hsub : A.IsAddSubgroup V) (hinv : A.IsAutInvariant V) :
    (∀ x c, V x → A.IsSandwich c → V (A.br x c)) ∧
    (∀ x y, V x → A.IsSandwichSpan y → V (A.br x y) ∧ V (A.br y x)) := by
  have hsand : ∀ x c, V x → A.IsSandwich c → V (A.br x c) := by
    intro x c hx hc
    have hphi : V (A.add x (A.br x c)) := hinv (A.sandwichAut c hc) x hx
    have hnegx : V (A.neg x) := hsub.2.2 x hx
    have hsum : V (A.add (A.neg x) (A.add x (A.br x c))) := hsub.2.1 _ _ hnegx hphi
    rw [← A.add_assoc, A.neg_add, A.zero_add] at hsum
    exact hsum
  refine ⟨hsand, ?_⟩
  intro x y hx hy
  have hright : V (A.br x y) := by
    induction hy with
    | zero => rw [A.br_zero_right]; exact hsub.1
    | sand hc => exact hsand x _ hx hc
    | add _ _ iha ihb => rw [A.br_add_right]; exact hsub.2.1 _ _ iha ihb
  refine ⟨hright, ?_⟩
  rw [A.br_anticomm]
  exact hsub.2.2 _ hright

end LieRing

#print axioms LieRing.sandwichAut
#print axioms LieRing.thm_lm_verbalvectorspacesareideals

end SandwichLieAutomorphisms
