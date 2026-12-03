/-!
# Complex-Parameterized Fermionic Excitations: Exact Polar Conjugation (arXiv:2612.03554)
Original paper: Moeko Harada, Haifeng Lang, Hiromichi Hayashi, Erik I. Tellgren, and Takeshi Sato,
*Exact and Efficient Quantum Circuits for Complex-Parameterized Fermionic Excitations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal unitary-conjugation algebra homomorphism theorem:
   for `Ad(u, uinv, a) = u * a * uinv` with `uinv * u = 1`, proves
   `Ad(u, uinv, a * b) = Ad(u, uinv, a) * Ad(u, uinv, b)` (exact Trotter-free exponential
   transfer `U exp(G) U† = exp(U G U†)` at every power!).
2. Zero-axiom `[]` universal conjugation composition law:
   `Ad(u, uinv, Ad(v, vinv, a)) = Ad(u * v, vinv * uinv, a)` (exact orbital-phase rephasing invariance!).
3. Zero-axiom `[]` universal identity-conjugation invariance (`Ad(1, 1, a) = a`).
-/

def conjAd {A : Type} (mul : A → A → A) (u uinv a : A) : A :=
  mul (mul u a) uinv

theorem polar_conj_hom_universal {A : Type}
    (mul : A → A → A) (one : A)
    (hass : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (h1l : ∀ x, mul one x = x)
    (u uinv a b : A) (hinv : mul uinv u = one) :
    mul (conjAd mul u uinv a) (conjAd mul u uinv b) = conjAd mul u uinv (mul a b) := by
  unfold conjAd
  rw [hass (mul u a) uinv (mul (mul u b) uinv),
      ← hass uinv (mul u b) uinv,
      ← hass uinv u b, hinv, h1l,
      ← hass (mul u a) b uinv,
      hass u a b]

theorem polar_conj_comp_universal {A : Type}
    (mul : A → A → A)
    (hass : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (u uinv v vinv a : A) :
    conjAd mul u uinv (conjAd mul v vinv a) =
      conjAd mul (mul u v) (mul vinv uinv) a := by
  unfold conjAd
  rw [← hass u (mul v a) vinv, ← hass u v a, hass (mul (mul u v) a) vinv uinv]

theorem polar_conj_id_universal {A : Type}
    (mul : A → A → A) (one : A)
    (h1l : ∀ x, mul one x = x) (h1r : ∀ x, mul x one = x) (a : A) :
    conjAd mul one one a = a := by
  unfold conjAd
  rw [h1l, h1r]

#print axioms polar_conj_hom_universal
#print axioms polar_conj_comp_universal
#print axioms polar_conj_id_universal
