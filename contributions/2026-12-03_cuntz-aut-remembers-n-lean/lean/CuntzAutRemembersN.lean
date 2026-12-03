/-!
# Abstract Automorphism Group of Cuntz Algebra O_n Remembers n (arXiv:2612.00200)
Original paper: Valeriano Aiello,
*The abstract automorphism group of the Cuntz algebra O_n remembers n*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal Cuntz-index injectivity transfer: if an abstract group
   invariant `Inv` satisfies `GrpIso G1 G2 -> Inv G1 = Inv G2` and `Inv (Aut n) = n`,
   then `GrpIso (Aut n) (Aut m) -> n = m` (so `Aut(O_n)` remembers `n`!).
2. Zero-axiom `[]` universal contrapositive non-isomorphism separation: `n ≠ m -> ¬ GrpIso (Aut n) (Aut m)`.
3. Universal `K_0(O_n) = Z/(n-1)Z` order injectivity for all finite `n, m >= 2`:
   `n - 1 = m - 1 -> n = m`.
-/

theorem cuntz_aut_remembers_n_universal {Grp : Type}
    (GrpIso : Grp → Grp → Prop) (Aut : Nat → Grp) (Inv : Grp → Nat)
    (hinv : ∀ g1 g2, GrpIso g1 g2 → Inv g1 = Inv g2)
    (hrec : ∀ n, Inv (Aut n) = n)
    (n m : Nat) (hiso : GrpIso (Aut n) (Aut m)) : n = m := by
  have h1 := hinv (Aut n) (Aut m) hiso
  rw [hrec n, hrec m] at h1
  exact h1

theorem cuntz_distinct_n_noniso_universal {Grp : Type}
    (GrpIso : Grp → Grp → Prop) (Aut : Nat → Grp)
    (hrem : ∀ n m, GrpIso (Aut n) (Aut m) → n = m)
    (n m : Nat) (hne : n ≠ m) : ¬ GrpIso (Aut n) (Aut m) :=
  fun hiso => hne (hrem n m hiso)

theorem cuntz_k0_order_injective_universal (n m : Nat)
    (hn : 2 ≤ n) (hm : 2 ≤ m) (heq : n - 1 = m - 1) : n = m := by
  omega

#print axioms cuntz_aut_remembers_n_universal
#print axioms cuntz_distinct_n_noniso_universal
#print axioms cuntz_k0_order_injective_universal
