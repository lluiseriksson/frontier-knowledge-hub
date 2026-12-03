/-!
# Quantum Program Verification & Quantum SAT/SMT: Ortholattice Predicate Laws (arXiv:2612.00595)
Original paper: Mingsheng Ying,
*Quantum Program Verification Needs a New SAT/SMT Solver*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal orthocomplement bijection / injectivity theorem:
   for any quantum-predicate orthocomplement `perp : P -> P` satisfying involution
   `perp (perp p) = p`, `perp p = perp q -> p = q`!
2. Zero-axiom `[]` universal orthocomplement Galois equivalence (`a <= b <-> perp b <= perp a`):
   derived constructively from antitonicity and involution!
3. Zero-axiom `[]` universal quantum-predicate Hoare-triple precondition strengthening
   (`P' <= P ∧ Hoare P C Q -> Hoare P' C Q`).
-/

theorem orthocomp_injective_universal {P : Type} (perp : P → P)
    (hinvol : ∀ x, perp (perp x) = x) (x y : P) (heq : perp x = perp y) : x = y := by
  have h := congrArg perp heq
  rw [hinvol x, hinvol y] at h
  exact h

theorem orthocomp_antitone_iff_universal {P : Type} (le : P → P → Prop) (perp : P → P)
    (hinvol : ∀ x, perp (perp x) = x)
    (hanti : ∀ a b, le a b → le (perp b) (perp a))
    (a b : P) :
    le a b ↔ le (perp b) (perp a) :=
  ⟨hanti a b, fun h => by
    have h2 := hanti (perp b) (perp a) h
    rw [hinvol a, hinvol b] at h2
    exact h2⟩

theorem quantum_hoare_precond_strengthen_universal {Pred Prog : Type}
    (le : Pred → Pred → Prop) (htrans : ∀ a b c, le a b → le b c → le a c)
    (wp : Prog → Pred → Pred) (P' P Q : Pred) (C : Prog)
    (hstr : le P' P) (hhoare : le P (wp C Q)) :
    le P' (wp C Q) :=
  htrans P' P (wp C Q) hstr hhoare

#print axioms orthocomp_injective_universal
#print axioms orthocomp_antitone_iff_universal
#print axioms quantum_hoare_precond_strengthen_universal
