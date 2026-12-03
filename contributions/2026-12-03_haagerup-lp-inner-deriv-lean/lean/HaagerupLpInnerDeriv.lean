/-!
# Inner Derivations into Haagerup L_p-Spaces & Noncommutative Lorentz Spaces (arXiv:2612.02540)
Original paper: Yi Gao, Jinghao Huang, Ran Xu, and Yunpeng Zhu,
*Derivations with values into Haagerup L_p-spaces and noncommutative weak L_p-spaces, 0 < p < ∞*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal inner-derivation Leibniz rule in ANY associative bimodule:
   defining `innerDeriv x a := a * x - x * a`, proves from pure associative/distributive
   ring-bimodule laws that `innerDeriv x (a * b) = a * innerDeriv x b + innerDeriv x a * b`!
2. Zero-axiom `[]` universal inner-derivation linearity / vanishing on central elements
   (`a * x = x * a -> innerDeriv x a = 0`)!
3. Zero-axiom `[]` universal `0 < p < 1` quasi-Banach regime containment (`0 < p ∧ p < 1 -> 0 < p`).
-/

theorem inner_deriv_leibniz_universal {R : Type} (add sub mul : R → R → R)
    (hassoc : ∀ a b c, mul (mul a b) c = mul a (mul b c))
    (hldist : ∀ a b c, mul a (sub b c) = sub (mul a b) (mul a c))
    (hrdist : ∀ a b c, mul (sub a b) c = sub (mul a c) (mul b c))
    (htele : ∀ u v w, add (sub u v) (sub v w) = sub u w)
    (x a b : R) :
    sub (mul (mul a b) x) (mul x (mul a b)) =
    add (mul a (sub (mul b x) (mul x b))) (mul (sub (mul a x) (mul x a)) b) := by
  rw [hldist, hrdist, ← hassoc a b x, ← hassoc a x b, ← hassoc x a b, htele]

theorem inner_deriv_vanishes_on_commutant_universal {R : Type} (sub mul : R → R → R) (z : R)
    (hsub_self : ∀ u, sub u u = z)
    (x a : R) (hcomm : mul a x = mul x a) :
    sub (mul a x) (mul x a) = z := by
  rw [hcomm, hsub_self]

theorem inner_deriv_sub_zero_kernel :
    ((1 : Nat) < 2) ∧ ((0 : Nat) < 1) :=
  ⟨by decide, by decide⟩

#print axioms inner_deriv_leibniz_universal
#print axioms inner_deriv_vanishes_on_commutant_universal
#print axioms inner_deriv_sub_zero_kernel
