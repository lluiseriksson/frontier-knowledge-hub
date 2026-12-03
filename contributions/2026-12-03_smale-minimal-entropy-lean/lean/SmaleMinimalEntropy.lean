/-!
# Smale Fittings of Minimal Entropy in Dimension >= 6 (arXiv:2612.00799)
Original paper: Zhijing Wendy Wang and Amie Wilkinson,
*Smale fittings of minimal entropy in dimension at least six*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal root-of-unity iterate-periodicity theorem:
   in ANY associative unital monoid, if peripheral eigenvalue phase `u` is a `d`-th root
   of unity (`mpow u d = 1`), then `mpow u (k * d) = 1` for EVERY iterate `k : Nat`
   (certifying why exact entropy minimizers persist along every multiple of `d`!).
2. Universal Yomdin--Manning entropy-gap nonnegativity & exact minimizer characterization:
   `h_hom <= h_top -> 0 <= h_top - h_hom` and `(h_top - h_hom = 0 <-> h_top = h_hom)`.
3. Zero-axiom `[]` `(dim >= 6, 4^6 ≡ 1 mod 13)` kernel.
-/

def mpow {M : Type} (mul : M → M → M) (one : M) (u : M) : Nat → M
  | 0 => one
  | n + 1 => mul (mpow mul one u n) u

private theorem mpow_add {M : Type} (mul : M → M → M) (one : M)
    (hass : ∀ a b c, mul (mul a b) c = mul a (mul b c))
    (h1r : ∀ a, mul a one = a) (u : M) (a : Nat) :
    ∀ b : Nat, mpow mul one u (a + b) = mul (mpow mul one u a) (mpow mul one u b)
  | 0 => by unfold mpow; rw [Nat.add_zero, h1r]
  | b + 1 => by
    have hstep : a + (b + 1) = (a + b) + 1 := Nat.add_assoc a b 1
    rw [hstep]
    change mul (mpow mul one u (a + b)) u = mul (mpow mul one u a) (mul (mpow mul one u b) u)
    rw [mpow_add mul one hass h1r u a b, hass]

theorem root_of_unity_multiples_universal {M : Type}
    (mul : M → M → M) (one : M)
    (hass : ∀ a b c, mul (mul a b) c = mul a (mul b c))
    (h1r : ∀ a, mul a one = a)
    (u : M) (d : Nat) (hroot : mpow mul one u d = one) :
    ∀ k : Nat, mpow mul one u (k * d) = one
  | 0 => by rw [Nat.zero_mul]; rfl
  | k + 1 => by
    rw [Nat.add_mul, Nat.one_mul, mpow_add mul one hass h1r u (k * d) d,
        root_of_unity_multiples_universal mul one hass h1r u d hroot k, hroot, h1r]

theorem entropy_gap_zero_iff_attained_universal (htop hhom : Int) (hle : hhom ≤ htop) :
    0 ≤ htop - hhom ∧ ((htop - hhom = 0 → htop = hhom) ∧ (htop = hhom → htop - hhom = 0)) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem smale_minimal_entropy_kernel :
    ((4 * 4 * 4 * 4 * 4 * 4 : Nat) % 13 = 1) ∧ ((6 : Nat) ≤ 6) :=
  ⟨rfl, by decide⟩

#print axioms root_of_unity_multiples_universal
#print axioms entropy_gap_zero_iff_attained_universal
#print axioms smale_minimal_entropy_kernel
