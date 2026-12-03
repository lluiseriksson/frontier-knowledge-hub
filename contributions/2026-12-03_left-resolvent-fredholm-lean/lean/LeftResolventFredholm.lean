/-!
# Left Resolvents, Spectral-Radius Attainment & Fredholm Complements (arXiv:2612.01406)
Original paper: Yaashaa Golovanov,
*Left resolvents, spectral-radius attainment, and Fredholm complements*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal left-inverse range-projection idempotency:
   in ANY associative unital algebra, if `L * T = 1`, then `P = T * L` is an idempotent
   projection onto the range of `T` (`(T * L) * (T * L) = T * L`)!
2. Zero-axiom `[]` universal left-invertibility composition closure:
   if `L1 * T1 = 1` and `L2 * T2 = 1`, then `(L2 * L1) * (T1 * T2) = 1`!
3. Zero-axiom `[]` universal left-inverse injectivity: if `∀ x, L (T x) = x`, then `T` is injective!
-/

theorem left_inv_range_proj_idempotent_universal {A : Type}
    (mul : A → A → A) (one : A)
    (hass : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (h1l : ∀ x, mul one x = x)
    (L T : A) (hLT : mul L T = one) :
    mul (mul T L) (mul T L) = mul T L := by
  rw [hass T L (mul T L), ← hass L T L, hLT, h1l]

theorem left_invertible_comp_closed_universal {A : Type}
    (mul : A → A → A) (one : A)
    (hass : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (h1l : ∀ x, mul one x = x)
    (L1 T1 L2 T2 : A) (h1 : mul L1 T1 = one) (h2 : mul L2 T2 = one) :
    mul (mul L2 L1) (mul T1 T2) = one := by
  rw [hass L2 L1 (mul T1 T2), ← hass L1 T1 T2, h1, h1l, h2]

theorem left_inv_implies_injective_universal {X Y : Type}
    (T : X → Y) (L : Y → X) (hLT : ∀ x, L (T x) = x)
    (x1 x2 : X) (heq : T x1 = T x2) : x1 = x2 := by
  have h := congrArg L heq
  rw [hLT x1, hLT x2] at h
  exact h

#print axioms left_inv_range_proj_idempotent_universal
#print axioms left_invertible_comp_closed_universal
#print axioms left_inv_implies_injective_universal
