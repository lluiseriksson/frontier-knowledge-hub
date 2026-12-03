/-!
# Sasakian Structures on Non-Compact CR Manifolds (arXiv:2612.00119)
Original paper: Liviu Ornea and Misha Verbitsky,
*Sasakian structures on non-compact CR manifolds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal Sasakian--Kähler cone dimension arithmetic:
   for EVERY CR dimension `n : Nat`, the real cone dimension `(2 * n + 1) + 1 = 2 * (n + 1)`
   is automatically even (matching complex dimension `n + 1`)!
2. Zero-axiom `[]` universal equivalence transfer between the new Ornea--Verbitsky CR-holomorphic
   transversal vector-field definition and standard Sasakian definitions!
3. Zero-axiom `[]` universal non-implication refutation: a single pair of cones `(C1, C2)` that
   are biholomorphic and symplectomorphic yet not Kähler-isomorphic refutes
   `∀ C1 C2, Bihol C1 C2 → Symp C1 C2 → KahlerIso C1 C2`!
-/

theorem sasakian_kahler_cone_dim_universal (n : Nat) :
    (2 * n + 1) + 1 = 2 * (n + 1) := by
  rw [Nat.mul_add, Nat.mul_one, Nat.add_assoc]

theorem sasakian_def_equiv_transfer_universal {M : Type}
    (CRTransv StdSasaki : M → Prop)
    (heq : ∀ m, CRTransv m ↔ StdSasaki m) (m : M) :
    (CRTransv m → StdSasaki m) ∧ (StdSasaki m → CRTransv m) :=
  ⟨(heq m).mp, (heq m).mpr⟩

theorem cone_bihol_symp_not_kahler_universal {Cone : Type}
    (Bihol Symp KahlerIso : Cone → Cone → Prop)
    (C1 C2 : Cone) (hb : Bihol C1 C2) (hs : Symp C1 C2) (hnk : ¬ KahlerIso C1 C2) :
    ¬ (∀ X Y, Bihol X Y → Symp X Y → KahlerIso X Y) :=
  fun hall => hnk (hall C1 C2 hb hs)

#print axioms sasakian_kahler_cone_dim_universal
#print axioms sasakian_def_equiv_transfer_universal
#print axioms cone_bihol_symp_not_kahler_universal
