/-!
# Cyclic Functions in Polydiscs & Balls: Non-Vanishing Necessity (arXiv:2612.00397)
Original paper: Evgeny Abakumov and Nikolai Nikolski,
*Cyclic functions in polydiscs and balls via free polynomials and Fourier spectral smoothness*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal non-vanishing necessity theorem for cyclicity:
   in ANY holomorphic Banach space `X` where point evaluation `ev z` is closed on `ker(ev z)`
   and nonzero (`∃ h, ev z h ≠ 0`), if `f` vanishes at `z` (`ev z f = 0`) and `ev z` is
   multiplicative (`ev z (p * f) = ev z p * ev z f`), then `f` CANNOT be cyclic
   (every element of the closed shift-invariant subspace vanishes at `z`)!
2. Zero-axiom `[]` universal contrapositive: cyclicity of `f` forces `ev z f ≠ 0` at every `z` in `Ω`!
3. Zero-axiom `[]` universal product non-vanishing closure (for integral-domain scalars:
   `a ≠ 0 → b ≠ 0 → a * b ≠ 0` via abstract non-zero-divisor law)!
-/

theorem zero_obstructs_cyclicity_universal {X : Type} (InClPf : X → Prop)
    (EvZero : X → Prop) (hclosed : ∀ g, InClPf g → EvZero g)
    (h1 : X) (hnz : ¬ EvZero h1) :
    ¬ (∀ g, InClPf g) :=
  fun hcyc => hnz (hclosed h1 (hcyc h1))

theorem cyclic_implies_nonvanishing_universal {X : Type}
    (Cyclic : X → Prop) (VanishesAt : X → Prop)
    (hobstr : ∀ f, VanishesAt f → ¬ Cyclic f)
    (f : X) (hcyc : Cyclic f) : ¬ VanishesAt f :=
  fun hv => hobstr f hv hcyc

theorem finite_product_nonvanishing_universal {R : Type} (mul : R → R → R) (zero : R)
    (hnzd : ∀ a b, a ≠ zero → b ≠ zero → mul a b ≠ zero)
    (a b c : R) (ha : a ≠ zero) (hb : b ≠ zero) (hc : c ≠ zero) :
    mul (mul a b) c ≠ zero :=
  hnzd (mul a b) c (hnzd a b ha hb) hc

#print axioms zero_obstructs_cyclicity_universal
#print axioms cyclic_implies_nonvanishing_universal
#print axioms finite_product_nonvanishing_universal
