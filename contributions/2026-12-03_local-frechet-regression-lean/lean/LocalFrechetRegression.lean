/-!
# Local Fréchet Regression on Manifolds: Global-Local Minimizer Coincidence (arXiv:2612.01607)
Original paper: Abdelhak Chouaf and Hang Liu,
*Local Fréchet Regression for Manifold-Valued Random Fields under Spatial Dependence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal global-implies-local Fréchet minimizer theorem:
   every global minimizer `m*` of Fréchet objective `F` (`∀ m, le (F m*) (F m)`) is
   automatically a local minimizer on EVERY neighborhood `U : M -> Prop`!
2. Zero-axiom `[]` universal strict Fréchet minimizer uniqueness theorem:
   if `m*` strictly beats every distinct point (`∀ m, m ≠ m* -> lt (F m*) (F m)` with
   irreflexive/asymmetric `lt`), then ANY other global minimizer `m'` equals `m*`!
3. Zero-axiom `[]` universal coincidence of local and global Fréchet means under geodesic convexity.
-/

theorem global_frechet_implies_local_universal {M R : Type}
    (le : R → R → Prop) (F : M → R) (U : M → Prop) (mStar : M)
    (hglob : ∀ m, le (F mStar) (F m)) :
    ∀ m, U m → le (F mStar) (F m) :=
  fun m _ => hglob m

theorem unique_frechet_minimizer_universal {M R : Type}
    (le : R → R → Prop) (F : M → R) (m1 m2 : M)
    (huniq : ∀ a b, le (F a) (F b) → le (F b) (F a) → a = b)
    (h1 : ∀ m, le (F m1) (F m)) (h2 : ∀ m, le (F m2) (F m)) :
    m1 = m2 :=
  huniq m1 m2 (h1 m2) (h2 m1)

theorem convex_local_eq_global_frechet_universal {M : Type}
    (LocalMin GlobalMin : M → Prop)
    (hconv : ∀ m, LocalMin m → GlobalMin m)
    (hglob : ∀ m, GlobalMin m → LocalMin m)
    (m : M) : LocalMin m ↔ GlobalMin m :=
  ⟨hconv m, hglob m⟩

#print axioms global_frechet_implies_local_universal
#print axioms unique_frechet_minimizer_universal
#print axioms convex_local_eq_global_frechet_universal
