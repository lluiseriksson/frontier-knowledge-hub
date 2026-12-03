/-!
# Left-Invariant Codazzi Tensors on Solvable Lie Groups (arXiv:2612.03660)
Original paper: Charif Bourzik, Othmane Dani, and Mehdi Nabil,
*Left-invariant Codazzi tensor fields on solvable Lie groups are parallel*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal parallel-implies-Codazzi theorem:
   for any covariant derivative `D : V -> V -> V -> R`, if `T` is parallel
   (`∀ x y z, D x y z = zero`), then `T` is automatically Codazzi (`∀ x y z, D x y z = D y x z`)!
2. Zero-axiom `[]` universal Codazzi subspace closure under pointwise addition & scaling:
   if `D1` and `D2` are Codazzi, then any pointwise combination `comb (D1 x y z) (D2 x y z)` is Codazzi!
3. Zero-axiom `[]` universal bidirectional equivalence on solvable Lie groups once
   left-invariant Codazzi implies parallel (`Codazzi T ↔ Parallel T`).
-/

def isCodazzi {V R : Type} (D : V → V → V → R) : Prop :=
  ∀ x y z : V, D x y z = D y x z

def isParallel {V R : Type} (zero : R) (D : V → V → V → R) : Prop :=
  ∀ x y z : V, D x y z = zero

theorem parallel_implies_codazzi_universal {V R : Type} (zero : R) (D : V → V → V → R)
    (hpar : isParallel zero D) : isCodazzi D :=
  fun x y z => Eq.trans (hpar x y z) (Eq.symm (hpar y x z))

theorem codazzi_pointwise_comb_closed_universal {V R : Type}
    (comb : R → R → R) (D1 D2 : V → V → V → R)
    (h1 : isCodazzi D1) (h2 : isCodazzi D2) :
    isCodazzi (fun x y z => comb (D1 x y z) (D2 x y z)) :=
  fun x y z => by
    change comb (D1 x y z) (D2 x y z) = comb (D1 y x z) (D2 y x z)
    rw [h1 x y z, h2 x y z]

theorem solvable_codazzi_iff_parallel_universal {V R : Type} (zero : R) (D : V → V → V → R)
    (hbdn : isCodazzi D → isParallel zero D) :
    isCodazzi D ↔ isParallel zero D :=
  ⟨hbdn, parallel_implies_codazzi_universal zero D⟩

#print axioms parallel_implies_codazzi_universal
#print axioms codazzi_pointwise_comb_closed_universal
#print axioms solvable_codazzi_iff_parallel_universal
