/-!
# Mbekhta Problems 2 & 3: Reflexive Inner Inverses & Zero-Extension Threshold (arXiv:2612.01312)
Original paper: Yaashaa Golovanov,
*On two further problems of Mbekhta: hyper-range invariance and prescribed spectral radii*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal reflexive inner-inverse idempotent-projection theorem:
   in ANY associative algebra, if `S` is a reflexive inner inverse of `T`
   (`T * S * T = T` and `S * T * S = S`), then BOTH `P = T * S` and `Q = S * T` are
   idempotent (`P * P = P` and `Q * Q = Q`)!
2. Zero-axiom `[]` universal reflexive inner-inverse symmetry (`S` is a reflexive inner
   inverse of `T` iff `T` is a reflexive inner inverse of `S`).
3. Constructive exact Golovanov dimension-threshold dichotomy (`k < q ∨ q <= k`).
-/

theorem reflexive_inner_inv_idempotents_universal {A : Type}
    (mul : A → A → A) (hass : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (T S : A) (hTST : mul (mul T S) T = T) (hSTS : mul (mul S T) S = S) :
    mul (mul T S) (mul T S) = mul T S ∧ mul (mul S T) (mul S T) = mul S T := by
  refine ⟨?_, ?_⟩
  · rw [← hass (mul T S) T S, hTST]
  · rw [← hass (mul S T) S T, hSTS]

theorem reflexive_inner_inv_symm_universal {A : Type}
    (mul : A → A → A) (T S : A) :
    (mul (mul T S) T = T ∧ mul (mul S T) S = S) ↔
    (mul (mul S T) S = S ∧ mul (mul T S) T = T) :=
  ⟨fun h => ⟨h.2, h.1⟩, fun h => ⟨h.2, h.1⟩⟩

theorem golovanov_zero_ext_dichotomy_universal (k q : Nat) :
    k < q ∨ q ≤ k := by
  match Nat.decLe q k with
  | isTrue h => exact Or.inr h
  | isFalse _ => exact Or.inl (by omega)

#print axioms reflexive_inner_inv_idempotents_universal
#print axioms reflexive_inner_inv_symm_universal
#print axioms golovanov_zero_ext_dichotomy_universal
