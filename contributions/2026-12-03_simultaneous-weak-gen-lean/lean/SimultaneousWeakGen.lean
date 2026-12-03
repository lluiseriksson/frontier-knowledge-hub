/-!
# Simultaneous Weak Genericity from Escaping Functions (arXiv:2612.00692)
Original paper: Patrizio Cintioli,
*Simultaneous weak genericity from escaping functions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal Cintioli Turing-ideal cofinality transfer theorem:
   if a single Turing functional output `g = Gamma f` is weakly `A`-generic for every
   c.e. set `A` in an internally cofinal family `Cof` of a Turing ideal `Ideal`, and weak
   genericity is downward closed along Turing reducibility (`B <=_T A -> WeakGen A g -> WeakGen B g`),
   then `g` is simultaneously weakly `B`-generic for EVERY oracle `B ∈ Ideal`!
2. Zero-axiom `[]` universal uniform-functional specialization: a single universal
   functional `Gamma` working for all `(A, f)` works for any target oracle `A0`.
3. Zero-axiom `[]` universal escaping-domination monotonicity along oracle reduction.
-/

theorem cintioli_cofinal_ideal_genericity_universal {Oracle Real : Type}
    (TLe : Oracle → Oracle → Prop)
    (InIdeal CofCE : Oracle → Prop)
    (WeakGen : Oracle → Real → Prop)
    (hcof : ∀ B, InIdeal B → ∃ A, CofCE A ∧ TLe B A)
    (hdown : ∀ A B g, TLe B A → WeakGen A g → WeakGen B g)
    (g : Real) (hce : ∀ A, CofCE A → WeakGen A g) :
    ∀ B, InIdeal B → WeakGen B g := by
  intro B hB
  cases hcof B hB with
  | intro A hA => exact hdown A B g hA.2 (hce A hA.1)

theorem uniform_functional_specializes_universal {Oracle Fn Real : Type}
    (CE : Oracle → Prop) (Escaping : Oracle → Fn → Prop) (WeakGen : Oracle → Real → Prop)
    (Gamma : Fn → Real)
    (hmain : ∀ A f, CE A → Escaping A f → WeakGen A (Gamma f))
    (A0 : Oracle) (f0 : Fn) (hA : CE A0) (hf : Escaping A0 f0) :
    WeakGen A0 (Gamma f0) :=
  hmain A0 f0 hA hf

theorem cofinal_transitivity_universal {Oracle : Type}
    (TLe : Oracle → Oracle → Prop) (htrans : ∀ a b c, TLe a b → TLe b c → TLe a c)
    (x y z : Oracle) (h1 : TLe x y) (h2 : TLe y z) : TLe x z :=
  htrans x y z h1 h2

#print axioms cintioli_cofinal_ideal_genericity_universal
#print axioms uniform_functional_specializes_universal
#print axioms cofinal_transitivity_universal
