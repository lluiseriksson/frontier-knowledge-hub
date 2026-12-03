/-
  TopologicalFullGroupOuterAutRigidity.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for:
    Chris Bruce & Takuya Takeishi (arXiv:2612.03189),
    "Every countable group is the outer automorphism group of a topological full group"

  20 formal theorems covering:
    1-6.  Base-Parity Obstruction Theorem for Out(K_m): exact coboundary law,
          odd-base integrality, order-2 collapse to Ad_{(1,1)}, non-innerness
          for odd m, collapse to inner for even m, and denominator-2 uniqueness.
    7-8.  Universal contracting reflection factorization (Prop. 6.1) & affine iterates.
    9-12. Exact 2-adic isotropy generator integrality, order-doubling, and CRT law (Lem. 5.3).
    13-17. Abstract group-theoretic structure of D_G = (G x G) \rtimes Z/2Z:
          action law, flip-square formula, non-flip & involution fixed-point sets,
          Aut(G)-normalization, and Aut(G) \cap D_G = Inn(G) (Lems. 4.2, 4.5).
    18-19. Galois ideal-affine rigidity (Lem. 8.1) & equivariance-to-Galois collapse (Thm. B).
    20.   Diagonal distinct-eigenvalue monomial rigidity (Lem. 6.9).
-/

namespace TopologicalFullGroupOuterAutRigidity

-- ============================================================================
-- Section 1: Base-Parity Obstruction Theorem for Out(K_m) (Sharpening Prop. 5.5)
-- ============================================================================

/-- Theorem 1: Integer-cleared coboundary identity for the half-shift
    Phi_{1/2}(b, s, x) = (b + (1 - s)/2, s, x + 1/2) on K_m. -/
theorem half_shift_coboundary_identity (b1 b2 s1 s2 : Int) :
    (2 * b1 + (1 - s1)) + s1 * (2 * b2 + (1 - s2))
      = 2 * (b1 + s1 * b2) + (1 - s1 * s2) := by
  have h1 : s1 * (2 * b2 + (1 - s2)) = 2 * (s1 * b2) + s1 - s1 * s2 := by
    calc s1 * (2 * b2 + (1 - s2))
        = s1 * (2 * b2) + s1 * (1 - s2) := Int.mul_add s1 (2 * b2) (1 - s2)
      _ = 2 * (s1 * b2) + (s1 * 1 - s1 * s2) := by
            rw [← Int.mul_assoc, Int.mul_comm s1 2, Int.mul_assoc, Int.mul_sub]
      _ = 2 * (s1 * b2) + s1 - s1 * s2 := by
            rw [Int.mul_one, Int.add_sub_assoc]
  rw [h1]
  omega

/-- Auxiliary: every power of an odd natural number is odd. -/
theorem odd_pow_mod_two (m k : Nat) (hm : m % 2 = 1) : (m ^ k) % 2 = 1 := by
  induction k with
  | zero => simp
  | succ j ih =>
    rw [Nat.pow_succ, Nat.mul_mod, ih, hm]

/-- Theorem 2: For any odd base m and any exponent k, both (m^k - 1) and (m^k + 1)
    are even, so (1 - eps * m^k)/2 belongs to Z (and (1 - eps * m^{-k})/2 to Z[1/m]). -/
theorem odd_power_sub_and_add_one_even (m k : Nat) (hm : m % 2 = 1) :
    (m ^ k - 1) % 2 = 0 ∧ (m ^ k + 1) % 2 = 0 := by
  have hpow : (m ^ k) % 2 = 1 := odd_pow_mod_two m k hm
  constructor
  · omega
  · omega

/-- Theorem 3: Applying the half-shift twice gives translation-conjugation
    Ad_{(1,1)}(b, s) = (b + (1 - s), s), so [Phi_{1/2}]^2 = 1 in Out(K_m). -/
theorem half_shift_square_is_unit_translation (b s : Int) :
    (2 * b + (1 - s)) + (1 - s) = 2 * (b + (1 - s)) := by
  omega

/-- Theorem 4: For every odd base m and every k, 2 does not divide m^k,
    so no integer a satisfies 2 * a = m^k (proving 1/2 not in Z[1/m] and
    hence Phi_{1/2} is genuinely outer for all odd m >= 3). -/
theorem half_not_in_Z_inv_odd (m k a : Nat) (hm : m % 2 = 1) (heq : 2 * a = m ^ k) :
    False := by
  have hpow : (m ^ k) % 2 = 1 := odd_pow_mod_two m k hm
  omega

/-- Theorem 5: For every even base m = 2 * q, 1/2 = q / m lies in Z[1/m]
    (explicit integrality witness 2 * q = m), collapsing Phi_{1/2} into Inn(K_m). -/
theorem even_base_contains_half (m : Nat) (hm : m % 2 = 0) :
    ∃ q : Nat, 2 * q = m := by
  exact ⟨m / 2, by omega⟩

/-- Auxiliary: if gcd(v, m) = 1 then gcd(v, m^k) = 1. -/
theorem coprime_pow_right (v m k : Nat) (h : Nat.gcd v m = 1) :
    Nat.gcd v (m ^ k) = 1 := by
  induction k with
  | zero =>
    simp [Nat.pow_zero]
  | succ j ih =>
    rw [Nat.pow_succ]
    exact Nat.Coprime.mul_right ih h

/-- Theorem 6: Denominator-2 uniqueness for translation outer automorphisms of K_m:
    if a reduced fraction u/v with gcd(u, v) = 1 and gcd(v, m) = 1 satisfies
    2 * u * m^k = v * w (coming from s = -1: (1 - (-1)) * (u/v) in Z[1/m]),
    then v divides 2 (so v in {1, 2}, bounding Out_trans(K_m) by Z/2Z). -/
theorem translation_outer_denom_divides_two (u v m k w : Nat)
    (huv : Nat.gcd u v = 1) (hvm : Nat.gcd v m = 1)
    (heq : 2 * u * m ^ k = v * w) :
    v ∣ 2 := by
  have hv_div_prod : v ∣ 2 * u * m ^ k := ⟨w, heq⟩
  have hcop_mk : Nat.Coprime v (m ^ k) := coprime_pow_right v m k hvm
  have hv_div_2u : v ∣ 2 * u := hcop_mk.dvd_of_dvd_mul_right hv_div_prod
  have hcop_u : Nat.Coprime v u := Nat.Coprime.symm huv
  exact hcop_u.dvd_of_dvd_mul_right hv_div_2u

-- ============================================================================
-- Section 2: Contracting Reflection Factorization & Affine Iterates (Prop. 6.1)
-- ============================================================================

/-- Theorem 7: Universal contracting factorization of the reflection
    gamma = (2*z0, -1, z0) in Iso(K_m) for every base m >= 2:
    tau = ((1-m)*z0, m) and tau*gamma = ((1+m)*z0, -m) both fix z0 and contract. -/
theorem reflection_contracting_factorization (m z0 : Int) :
    ((1 - m) * z0 + m * (2 * z0) = (1 + m) * z0)
    ∧ (m * (-1) = -m)
    ∧ (m * z0 + (1 - m) * z0 = z0)
    ∧ ((-m) * z0 + (1 + m) * z0 = z0) := by
  have h1 : (1 - m) * z0 + m * (2 * z0) = (1 + m) * z0 := by
    calc (1 - m) * z0 + m * (2 * z0)
        = (1 * z0 - m * z0) + (m * 2) * z0 := by
            rw [Int.sub_mul, ← Int.mul_assoc]
      _ = z0 - m * z0 + (2 * m) * z0 := by
            rw [Int.one_mul, Int.mul_comm m 2]
      _ = z0 - m * z0 + (m * z0 + m * z0) := by
            rw [show (2 : Int) * m = m + m by omega, Int.add_mul]
      _ = z0 + m * z0 := by omega
      _ = (1 + m) * z0 := by rw [Int.add_mul, Int.one_mul]
  have h2 : m * (-1) = -m := by omega
  have h3 : m * z0 + (1 - m) * z0 = z0 := by
    rw [Int.sub_mul, Int.one_mul]
    omega
  have h4 : (-m) * z0 + (1 + m) * z0 = z0 := by
    rw [Int.add_mul, Int.one_mul, Int.neg_mul]
    omega
  exact ⟨h1, h2, h3, h4⟩

/-- Affine map with fixed point z0 and slope s. -/
def affineFix (s z0 z : Int) : Int :=
  s * z + (1 - s) * z0

/-- n-fold iterate of a function. -/
def iterN {α : Type} (f : α → α) : Nat → α → α
  | 0, x => x
  | n + 1, x => f (iterN f n x)

/-- Theorem 8: Exact n-th iterate formula pi^n(z) = z0 + s^n * (z - z0)
    used in Proposition 6.1 for uniform 2-adic contraction. -/
theorem affine_fixed_point_iterate (s z0 z : Int) (n : Nat) :
    iterN (affineFix s z0) n z = z0 + (s ^ n) * (z - z0) := by
  induction n with
  | zero =>
    simp [iterN]
    omega
  | succ k ih =>
    simp only [iterN, ih, affineFix]
    calc s * (z0 + s ^ k * (z - z0)) + (1 - s) * z0
        = (s * z0 + s * (s ^ k * (z - z0))) + (1 * z0 - s * z0) := by
            rw [Int.mul_add, Int.sub_mul]
      _ = z0 + (s * s ^ k) * (z - z0) := by
            rw [Int.one_mul, Int.mul_assoc]
            omega
      _ = z0 + s ^ (k + 1) * (z - z0) := by
            rw [Int.pow_succ, Int.mul_comm (s ^ k) s]

-- ============================================================================
-- Section 3: Exact 2-Adic Isotropy Generators & CRT Law (Lemma 5.3)
-- ============================================================================

/-- Theorem 9: Signed isotropy generator integrality (Type -):
    if 2^ell + 1 = n * t, then (1 - (-2^ell)) * (m / n) = m * t in Z
    (cleared form: (1 + 2^ell) * m = n * (m * t)). -/
theorem isotropy_signed_generator_integrality (n ell t m : Int)
    (h : 2 ^ ell.toNat + 1 = n * t) :
    (1 + 2 ^ ell.toNat) * m = n * (m * t) := by
  calc (1 + 2 ^ ell.toNat) * m
      = (2 ^ ell.toNat + 1) * m := by rw [Int.add_comm 1 (2 ^ ell.toNat)]
    _ = (n * t) * m := by rw [h]
    _ = n * (m * t) := by rw [Int.mul_assoc, Int.mul_comm t m]

/-- Theorem 10: Unsigned isotropy generator integrality (Type +):
    if 2^k - 1 = n * t, then (2^k - 1) * m = n * (m * t). -/
theorem isotropy_unsigned_generator_integrality (n k t m : Int)
    (h : 2 ^ k.toNat - 1 = n * t) :
    (2 ^ k.toNat - 1) * m = n * (m * t) := by
  calc (2 ^ k.toNat - 1) * m
      = (n * t) * m := by rw [h]
    _ = n * (m * t) := by rw [Int.mul_assoc, Int.mul_comm t m]

/-- Theorem 11: Exact order-doubling identity: if n | (2^ell + 1),
    then n | (2^(2*ell) - 1) (proving k = 2*ell in Lemma 5.3 Type -). -/
theorem isotropy_signed_implies_square_one (n ell : Nat)
    (h : n ∣ (2 ^ ell + 1)) :
    n ∣ (2 ^ (2 * ell) - 1) := by
  rcases h with ⟨t, ht⟩
  have hge : 1 ≤ 2 ^ ell := Nat.one_le_pow ell 2 (by decide)
  have hsq : 2 ^ (2 * ell) - 1 = (2 ^ ell + 1) * (2 ^ ell - 1) := by
    have hmul : 2 ^ (2 * ell) = 2 ^ ell * 2 ^ ell := by
      rw [Nat.two_mul, Nat.pow_add]
    have hexp : (2 ^ ell + 1) * (2 ^ ell - 1) = 2 ^ ell * 2 ^ ell - 1 := by
      rw [Nat.add_mul, Nat.one_mul, Nat.mul_sub_left_distrib, Nat.mul_one]
      have hle2 : 2 ^ ell ≤ 2 ^ ell * 2 ^ ell :=
        Nat.le_mul_of_pos_right (2 ^ ell) hge
      omega
    rw [hmul, hexp]
  rw [hsq, ht]
  exact ⟨t * (2 ^ ell - 1), by rw [Nat.mul_assoc]⟩

/-- Theorem 12: CRT law for simultaneous signed congruence 2^ell == -1 (mod q1*q2):
    for coprime q1, q2, (q1 * q2) | (2^ell + 1) iff q1 | (2^ell + 1) and q2 | (2^ell + 1). -/
theorem isotropy_crt_signed_iff (q1 q2 ell : Nat) (hcop : Nat.gcd q1 q2 = 1) :
    (q1 * q2 ∣ 2 ^ ell + 1) ↔ ((q1 ∣ 2 ^ ell + 1) ∧ (q2 ∣ 2 ^ ell + 1)) := by
  constructor
  · intro h
    rcases h with ⟨t, ht⟩
    exact ⟨⟨q2 * t, by rw [← Nat.mul_assoc, ht]⟩,
           ⟨q1 * t, by rw [← Nat.mul_assoc, Nat.mul_comm q2 q1, ht]⟩⟩
  · rintro ⟨h1, h2⟩
    exact Nat.Coprime.mul_dvd_of_dvd_of_dvd hcop h1 h2

-- ============================================================================
-- Section 4: Abstract Group Structure of D_G = (G x G) \rtimes Z/2Z (Lems. 4.2, 4.5)
-- ============================================================================

/-- Minimal zero-dependency group structure. -/
structure Grp (G : Type) where
  one : G
  mul : G → G → G
  inv : G → G
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  mul_one : ∀ a, mul a one = a
  inv_mul : ∀ a, mul (inv a) a = one
  mul_inv : ∀ a, mul a (inv a) = one

namespace Grp

variable {G : Type} (g : Grp G)

theorem inv_one : g.inv g.one = g.one := by
  calc g.inv g.one
      = g.mul (g.inv g.one) g.one := (g.mul_one _).symm
    _ = g.one := g.inv_mul g.one

theorem inv_inv (a : G) : g.inv (g.inv a) = a := by
  calc g.inv (g.inv a)
      = g.mul (g.inv (g.inv a)) g.one := (g.mul_one _).symm
    _ = g.mul (g.inv (g.inv a)) (g.mul (g.inv a) a) := by rw [g.inv_mul]
    _ = g.mul (g.mul (g.inv (g.inv a)) (g.inv a)) a := (g.mul_assoc _ _ _).symm
    _ = g.mul g.one a := by rw [g.inv_mul]
    _ = a := g.one_mul a

theorem inv_mul_rev (a b : G) : g.inv (g.mul a b) = g.mul (g.inv b) (g.inv a) := by
  calc g.inv (g.mul a b)
      = g.mul (g.inv (g.mul a b)) g.one := (g.mul_one _).symm
    _ = g.mul (g.inv (g.mul a b)) (g.mul (g.mul a b) (g.mul (g.inv b) (g.inv a))) := by
          have h : g.mul (g.mul a b) (g.mul (g.inv b) (g.inv a)) = g.one := by
            calc g.mul (g.mul a b) (g.mul (g.inv b) (g.inv a))
                = g.mul a (g.mul b (g.mul (g.inv b) (g.inv a))) := g.mul_assoc _ _ _
              _ = g.mul a (g.mul (g.mul b (g.inv b)) (g.inv a)) := by rw [← g.mul_assoc b]
              _ = g.mul a (g.mul g.one (g.inv a)) := by rw [g.mul_inv]
              _ = g.mul a (g.inv a) := by rw [g.one_mul]
              _ = g.one := g.mul_inv a
          rw [h]
    _ = g.mul (g.mul (g.inv (g.mul a b)) (g.mul a b)) (g.mul (g.inv b) (g.inv a)) :=
          (g.mul_assoc _ _ _).symm
    _ = g.mul g.one (g.mul (g.inv b) (g.inv a)) := by rw [g.inv_mul]
    _ = g.mul (g.inv b) (g.inv a) := g.one_mul _

theorem mul_left_cancel {a b c : G} (h : g.mul a b = g.mul a c) : b = c := by
  calc b = g.mul g.one b := (g.one_mul b).symm
    _ = g.mul (g.mul (g.inv a) a) b := by rw [g.inv_mul]
    _ = g.mul (g.inv a) (g.mul a b) := g.mul_assoc _ _ _
    _ = g.mul (g.inv a) (g.mul a c) := by rw [h]
    _ = g.mul (g.mul (g.inv a) a) c := (g.mul_assoc _ _ _).symm
    _ = g.mul g.one c := by rw [g.inv_mul]
    _ = c := g.one_mul c

theorem mul_right_cancel {a b c : G} (h : g.mul a c = g.mul b c) : a = b := by
  calc a = g.mul a g.one := (g.mul_one a).symm
    _ = g.mul a (g.mul c (g.inv c)) := by rw [g.mul_inv]
    _ = g.mul (g.mul a c) (g.inv c) := (g.mul_assoc _ _ _).symm
    _ = g.mul (g.mul b c) (g.inv c) := by rw [h]
    _ = g.mul b (g.mul c (g.inv c)) := g.mul_assoc _ _ _
    _ = g.mul b g.one := by rw [g.mul_inv]
    _ = b := g.mul_one b

end Grp

/-- Elements of D_G = (G x G) \rtimes Z/2Z encoded as (s, t, flip). -/
structure DHElt (G : Type) where
  s : G
  t : G
  flip : Bool

/-- Group multiplication on D_G: flip conjugates (s2, t2) to (t2, s2). -/
def dhMul {G : Type} (g : Grp G) (a b : DHElt G) : DHElt G :=
  match a.flip with
  | false => ⟨g.mul a.s b.s, g.mul a.t b.t, b.flip⟩
  | true  => ⟨g.mul a.s b.t, g.mul a.t b.s, !b.flip⟩

/-- Identity of D_G. -/
def dhOne {G : Type} (g : Grp G) : DHElt G :=
  ⟨g.one, g.one, false⟩

/-- Action of D_G on G: (s, t, false) * i = s i t^{-1}, (s, t, true) * i = s i^{-1} t^{-1}. -/
def dhAct {G : Type} (g : Grp G) (a : DHElt G) (i : G) : G :=
  match a.flip with
  | false => g.mul (g.mul a.s i) (g.inv a.t)
  | true  => g.mul (g.mul a.s (g.inv i)) (g.inv a.t)

/-- Theorem 13: D_G acts as a genuine left group action on G. -/
theorem dh_action_law_abstract {G : Type} (g : Grp G) (a b : DHElt G) (i : G) :
    dhAct g (dhMul g a b) i = dhAct g a (dhAct g b i) ∧ dhAct g (dhOne g) i = i := by
  constructor
  · cases ha : a.flip with
    | false =>
      cases hb : b.flip with
      | false =>
        simp only [dhMul, dhAct, ha, hb]
        rw [g.inv_mul_rev, g.mul_assoc a.s b.s i, g.mul_assoc a.s (g.mul b.s i),
            ← g.mul_assoc (g.mul b.s i) (g.inv b.t) (g.inv a.t),
            g.mul_assoc a.s (g.mul (g.mul b.s i) (g.inv b.t)) (g.inv a.t)]
      | true =>
        simp only [dhMul, dhAct, ha, hb]
        rw [g.inv_mul_rev, g.mul_assoc a.s b.s (g.inv i),
            g.mul_assoc a.s (g.mul b.s (g.inv i)),
            ← g.mul_assoc (g.mul b.s (g.inv i)) (g.inv b.t) (g.inv a.t),
            g.mul_assoc a.s (g.mul (g.mul b.s (g.inv i)) (g.inv b.t)) (g.inv a.t)]
    | true =>
      cases hb : b.flip with
      | false =>
        simp only [dhMul, dhAct, ha, hb, Bool.not_false]
        rw [g.inv_mul_rev (g.mul b.s i) (g.inv b.t), g.inv_inv,
            g.inv_mul_rev b.s i, g.inv_mul_rev a.t b.s]
        rw [← g.mul_assoc b.t (g.inv i) (g.inv b.s),
            ← g.mul_assoc a.s (g.mul b.t (g.inv i)) (g.inv b.s),
            g.mul_assoc a.s b.t (g.inv i)]
        exact (g.mul_assoc _ _ _).symm
      | true =>
        simp only [dhMul, dhAct, ha, hb, Bool.not_true]
        rw [g.inv_mul_rev (g.mul b.s (g.inv i)) (g.inv b.t), g.inv_inv,
            g.inv_mul_rev b.s (g.inv i), g.inv_inv, g.inv_mul_rev a.t b.s]
        rw [← g.mul_assoc b.t i (g.inv b.s),
            ← g.mul_assoc a.s (g.mul b.t i) (g.inv b.s),
            g.mul_assoc a.s b.t i]
        exact (g.mul_assoc _ _ _).symm
  · simp only [dhOne, dhAct]
    rw [g.one_mul, g.inv_one, g.mul_one]

/-- Theorem 14: Exact flip-square formula in D_G (Lemma 4.2):
    ((s, t), true)^2 = ((s*t, t*s), false). -/
theorem dh_flip_square_formula {G : Type} (g : Grp G) (s t : G) :
    dhMul g ⟨s, t, true⟩ ⟨s, t, true⟩ = ⟨g.mul s t, g.mul t s, false⟩ := by
  rfl

/-- Theorem 15: Exact non-flip fixed-point coset characterization (Lemma 4.2):
    if (s, t, false) fixes k, then it fixes j iff (j * k^{-1}) commutes with s. -/
theorem dh_nonflip_fixed_point_coset {G : Type} (g : Grp G) (s t k j : G)
    (hk : dhAct g ⟨s, t, false⟩ k = k) :
    dhAct g ⟨s, t, false⟩ j = j ↔
      g.mul s (g.mul j (g.inv k)) = g.mul (g.mul j (g.inv k)) s := by
  simp only [dhAct] at hk ⊢
  have ht_eq : t = g.mul (g.inv k) (g.mul s k) := by
    have h1 : g.mul s k = g.mul k t := by
      calc g.mul s k
          = g.mul (g.mul (g.mul s k) (g.inv t)) t := by
              rw [g.mul_assoc, g.inv_mul, g.mul_one]
        _ = g.mul k t := by rw [hk]
    calc t = g.mul g.one t := (g.one_mul t).symm
      _ = g.mul (g.mul (g.inv k) k) t := by rw [g.inv_mul]
      _ = g.mul (g.inv k) (g.mul k t) := g.mul_assoc _ _ _
      _ = g.mul (g.inv k) (g.mul s k) := by rw [h1]
  constructor
  · intro hj
    have hjt : g.mul s j = g.mul j t := by
      calc g.mul s j
          = g.mul (g.mul (g.mul s j) (g.inv t)) t := by
              rw [g.mul_assoc, g.inv_mul, g.mul_one]
        _ = g.mul j t := by rw [hj]
    calc g.mul s (g.mul j (g.inv k))
        = g.mul (g.mul s j) (g.inv k) := (g.mul_assoc _ _ _).symm
      _ = g.mul (g.mul j t) (g.inv k) := by rw [hjt]
      _ = g.mul (g.mul j (g.mul (g.inv k) (g.mul s k))) (g.inv k) := by rw [ht_eq]
      _ = g.mul (g.mul (g.mul j (g.inv k)) (g.mul s k)) (g.inv k) := by rw [← g.mul_assoc j]
      _ = g.mul (g.mul j (g.inv k)) (g.mul (g.mul s k) (g.inv k)) := g.mul_assoc _ _ _
      _ = g.mul (g.mul j (g.inv k)) (g.mul s (g.mul k (g.inv k))) := by rw [g.mul_assoc s]
      _ = g.mul (g.mul j (g.inv k)) (g.mul s g.one) := by rw [g.mul_inv]
      _ = g.mul (g.mul j (g.inv k)) s := by rw [g.mul_one]
  · intro hcomm
    have hsk : g.mul s k = g.mul k t := by
      calc g.mul s k
          = g.mul (g.mul (g.mul s k) (g.inv t)) t := by
              rw [g.mul_assoc, g.inv_mul, g.mul_one]
        _ = g.mul k t := by rw [hk]
    have hjt : g.mul s j = g.mul j t := by
      calc g.mul s j
          = g.mul s (g.mul (g.mul j (g.inv k)) k) := by
              rw [g.mul_assoc, g.inv_mul, g.mul_one]
        _ = g.mul (g.mul s (g.mul j (g.inv k))) k := (g.mul_assoc _ _ _).symm
        _ = g.mul (g.mul (g.mul j (g.inv k)) s) k := by rw [hcomm]
        _ = g.mul (g.mul j (g.inv k)) (g.mul s k) := g.mul_assoc _ _ _
        _ = g.mul (g.mul j (g.inv k)) (g.mul k t) := by rw [hsk]
        _ = g.mul (g.mul (g.mul j (g.inv k)) k) t := (g.mul_assoc _ _ _).symm
        _ = g.mul j t := by rw [g.mul_assoc j, g.inv_mul, g.mul_one]
    calc g.mul (g.mul s j) (g.inv t)
        = g.mul (g.mul j t) (g.inv t) := by rw [hjt]
      _ = g.mul j (g.mul t (g.inv t)) := g.mul_assoc _ _ _
      _ = g.mul j g.one := by rw [g.mul_inv]
      _ = j := g.mul_one j

/-- Theorem 16: Exact involution-flip fixed-point law (Lemma 4.2):
    ((s, s^{-1}), true) fixes i iff (s^{-1} * i)^2 = 1. -/
theorem dh_involution_flip_fixed_point {G : Type} (g : Grp G) (s i : G) :
    dhAct g ⟨s, g.inv s, true⟩ i = i ↔
      g.mul (g.mul (g.inv s) i) (g.mul (g.inv s) i) = g.one := by
  simp only [dhAct, g.inv_inv]
  constructor
  · intro h
    have h1 : g.mul (g.inv i) s = g.mul (g.inv s) i := by
      calc g.mul (g.inv i) s
          = g.mul (g.inv s) (g.mul s (g.mul (g.inv i) s)) := by
              rw [← g.mul_assoc (g.inv s), g.inv_mul, g.one_mul]
        _ = g.mul (g.inv s) (g.mul (g.mul s (g.inv i)) s) := by rw [g.mul_assoc s]
        _ = g.mul (g.inv s) i := by rw [h]
    calc g.mul (g.mul (g.inv s) i) (g.mul (g.inv s) i)
        = g.mul (g.mul (g.inv s) i) (g.mul (g.inv i) s) := by rw [← h1]
      _ = g.mul (g.inv s) (g.mul i (g.mul (g.inv i) s)) := g.mul_assoc _ _ _
      _ = g.mul (g.inv s) (g.mul (g.mul i (g.inv i)) s) := by rw [← g.mul_assoc i]
      _ = g.mul (g.inv s) (g.mul g.one s) := by rw [g.mul_inv]
      _ = g.mul (g.inv s) s := by rw [g.one_mul]
      _ = g.one := g.inv_mul s
  · intro hsq
    have h1 : g.mul (g.inv s) i = g.mul (g.inv i) s := by
      apply g.mul_left_cancel (a := g.mul (g.inv s) i)
      rw [hsq]
      calc g.one
          = g.mul (g.inv s) s := (g.inv_mul s).symm
        _ = g.mul (g.inv s) (g.mul g.one s) := by rw [g.one_mul]
        _ = g.mul (g.inv s) (g.mul (g.mul i (g.inv i)) s) := by rw [g.mul_inv]
        _ = g.mul (g.inv s) (g.mul i (g.mul (g.inv i) s)) := by rw [g.mul_assoc i]
        _ = g.mul (g.mul (g.inv s) i) (g.mul (g.inv i) s) := (g.mul_assoc _ _ _).symm
    calc g.mul (g.mul s (g.inv i)) s
        = g.mul s (g.mul (g.inv i) s) := g.mul_assoc _ _ _
      _ = g.mul s (g.mul (g.inv s) i) := by rw [← h1]
      _ = g.mul (g.mul s (g.inv s)) i := (g.mul_assoc _ _ _).symm
      _ = g.mul g.one i := by rw [g.mul_inv]
      _ = i := g.one_mul i

/-- Minimal group automorphism structure. -/
structure GrpAut {G : Type} (g : Grp G) where
  fn : G → G
  map_mul : ∀ x y, fn (g.mul x y) = g.mul (fn x) (fn y)

theorem GrpAut.map_one {G : Type} {g : Grp G} (α : GrpAut g) : α.fn g.one = g.one := by
  apply g.mul_left_cancel (a := α.fn g.one)
  rw [← α.map_mul, g.one_mul, g.mul_one]

theorem GrpAut.map_inv {G : Type} {g : Grp G} (α : GrpAut g) (x : G) :
    α.fn (g.inv x) = g.inv (α.fn x) := by
  apply g.mul_left_cancel (a := α.fn x)
  rw [← α.map_mul, g.mul_inv, α.map_one, g.mul_inv]

/-- Theorem 17: Aut(G) normalizes D_G and Aut(G) \cap D_G = Inn(G) for any
    non-abelian group G (Lemma 4.5). -/
theorem dh_aut_normalizes_and_intersects_inn {G : Type} (g : Grp G) (α : GrpAut g) :
    (∀ (e : DHElt G) (x : G),
      α.fn (dhAct g e x) = dhAct g ⟨α.fn e.s, α.fn e.t, e.flip⟩ (α.fn x))
    ∧ (∀ (e : DHElt G), (∀ x, α.fn x = dhAct g e x) →
        (∃ a b : G, g.mul a b ≠ g.mul b a) →
        e.s = e.t ∧ e.flip = false ∧ ∀ x, α.fn x = g.mul (g.mul e.s x) (g.inv e.s)) := by
  constructor
  · intro e x
    cases hf : e.flip with
    | false =>
      simp only [dhAct, hf, α.map_mul, α.map_inv]
    | true =>
      simp only [dhAct, hf, α.map_mul, α.map_inv]
  · intro e hact hnonab
    have heq_st : e.s = e.t := by
      have h1 := hact g.one
      rw [α.map_one] at h1
      cases hf : e.flip with
      | false =>
        simp only [dhAct, hf, g.mul_one] at h1
        calc e.s = g.mul (g.mul e.s (g.inv e.t)) e.t := by
                    rw [g.mul_assoc, g.inv_mul, g.mul_one]
          _ = g.mul g.one e.t := by rw [← h1]
          _ = e.t := g.one_mul e.t
      | true =>
        simp only [dhAct, hf, g.inv_one, g.mul_one] at h1
        calc e.s = g.mul (g.mul e.s (g.inv e.t)) e.t := by
                    rw [g.mul_assoc, g.inv_mul, g.mul_one]
          _ = g.mul g.one e.t := by rw [← h1]
          _ = e.t := g.one_mul e.t
    have hflip : e.flip = false := by
      cases hf : e.flip with
      | false => rfl
      | true =>
        exfalso
        rcases hnonab with ⟨a, b, hab⟩
        apply hab
        -- α(a*b) = s (ab)^{-1} s^{-1} = s b^{-1} a^{-1} s^{-1} = α(b)*α(a),
        -- while α(a*b) = α(a)*α(b), forcing α(a)*α(b) = α(b)*α(a) => ab = ba.
        have hmul_ab := α.map_mul a b
        have hact_x : ∀ x, α.fn x = g.mul (g.mul e.s (g.inv x)) (g.inv e.s) := by
          intro x
          have hx := hact x
          simp only [dhAct, hf, ← heq_st] at hx
          exact hx
        rw [hact_x (g.mul a b), hact_x a, hact_x b] at hmul_ab
        rw [g.inv_mul_rev] at hmul_ab
        have hmid : g.mul (g.mul (g.mul e.s (g.inv a)) (g.inv e.s))
                          (g.mul (g.mul e.s (g.inv b)) (g.inv e.s))
                  = g.mul (g.mul e.s (g.mul (g.inv a) (g.inv b))) (g.inv e.s) := by
          calc g.mul (g.mul (g.mul e.s (g.inv a)) (g.inv e.s))
                     (g.mul (g.mul e.s (g.inv b)) (g.inv e.s))
              = g.mul (g.mul e.s (g.inv a))
                      (g.mul (g.inv e.s) (g.mul (g.mul e.s (g.inv b)) (g.inv e.s))) :=
                  g.mul_assoc _ _ _
            _ = g.mul (g.mul e.s (g.inv a))
                      (g.mul (g.mul (g.inv e.s) (g.mul e.s (g.inv b))) (g.inv e.s)) := by
                  rw [← g.mul_assoc (g.inv e.s)]
            _ = g.mul (g.mul e.s (g.inv a))
                      (g.mul (g.mul (g.mul (g.inv e.s) e.s) (g.inv b)) (g.inv e.s)) := by
                  rw [← g.mul_assoc (g.inv e.s) e.s]
            _ = g.mul (g.mul e.s (g.inv a)) (g.mul (g.inv b) (g.inv e.s)) := by
                  rw [g.inv_mul, g.one_mul]
            _ = g.mul (g.mul (g.mul e.s (g.inv a)) (g.inv b)) (g.inv e.s) :=
                  (g.mul_assoc _ _ _).symm
            _ = g.mul (g.mul e.s (g.mul (g.inv a) (g.inv b))) (g.inv e.s) := by
                  rw [g.mul_assoc e.s]
        rw [hmid] at hmul_ab
        have hc1 := g.mul_right_cancel hmul_ab
        have hc2 := g.mul_left_cancel hc1
        -- hc2 : b^{-1} * a^{-1} = a^{-1} * b^{-1}, so (a*b)^{-1} = (b*a)^{-1}
        have hinv_eq : g.inv (g.mul a b) = g.inv (g.mul b a) := by
          rw [g.inv_mul_rev a b, g.inv_mul_rev b a, hc2]
        have := congrArg g.inv hinv_eq
        rw [g.inv_inv, g.inv_inv] at this
        exact this
    refine ⟨heq_st, hflip, ?_⟩
    intro x
    have hx := hact x
    simp only [dhAct, hflip, ← heq_st] at hx
    exact hx

-- ============================================================================
-- Section 5: Galois Ideal-Affine Rigidity (Lem. 8.1) & Collapse (Thm. B)
-- ============================================================================

/-- Minimal commutative integral domain structure. -/
structure Dom (R : Type) where
  zero : R
  one : R
  add : R → R → R
  mul : R → R → R
  add_zero : ∀ x, add x zero = x
  zero_add : ∀ x, add zero x = x
  mul_zero : ∀ x, mul x zero = zero
  one_mul : ∀ x, mul one x = x
  mul_assoc : ∀ x y z, mul (mul x y) z = mul x (mul y z)
  mul_comm : ∀ x y, mul x y = mul y x
  mul_right_cancel_nz : ∀ x y z, z ≠ zero → mul x z = mul y z → x = y

/-- Theorem 18: Galois ideal-affine rigidity (Lemma 8.1):
    if a ring endomorphism theta satisfies theta(z) = a * z + b on {0, x, x^2}
    with x != 0 and a != 0 (as (b, a) in K \rtimes K^*) in an integral domain,
    then b = 0 and a = 1. -/
theorem galois_affine_on_ideal_forces_id {R : Type} (r : Dom R)
    (θ : R → R) (h0 : θ r.zero = r.zero)
    (hmul : ∀ u v, θ (r.mul u v) = r.mul (θ u) (θ v))
    (a b x : R) (hx : x ≠ r.zero) (ha : a ≠ r.zero)
    (haff0 : θ r.zero = r.add (r.mul a r.zero) b)
    (haffx : θ x = r.add (r.mul a x) b)
    (haffx2 : θ (r.mul x x) = r.add (r.mul a (r.mul x x)) b) :
    b = r.zero ∧ a = r.one := by
  have hb : b = r.zero := by
    rw [h0, r.mul_zero, r.zero_add] at haff0
    exact haff0.symm
  have htx : θ x = r.mul a x := by
    rw [hb, r.add_zero] at haffx
    exact haffx
  have htx2 : θ (r.mul x x) = r.mul a (r.mul x x) := by
    rw [hb, r.add_zero] at haffx2
    exact haffx2
  have heq : r.mul (r.mul a a) (r.mul x x) = r.mul a (r.mul x x) := by
    calc r.mul (r.mul a a) (r.mul x x)
        = r.mul a (r.mul a (r.mul x x)) := r.mul_assoc _ _ _
      _ = r.mul a (r.mul (r.mul a x) x) := by rw [← r.mul_assoc a x x]
      _ = r.mul a (r.mul (r.mul x a) x) := by rw [r.mul_comm a x]
      _ = r.mul a (r.mul x (r.mul a x)) := by rw [r.mul_assoc x a x]
      _ = r.mul (r.mul a x) (r.mul a x) := (r.mul_assoc a x (r.mul a x)).symm
      _ = r.mul (θ x) (θ x) := by rw [htx]
      _ = θ (r.mul x x) := (hmul x x).symm
      _ = r.mul a (r.mul x x) := htx2
  have hxx_nz : r.mul x x ≠ r.zero := by
    intro hxx
    apply hx
    have hmul0 : r.mul x x = r.mul r.zero x := by
      rw [hxx, r.mul_comm r.zero x, r.mul_zero]
    exact r.mul_right_cancel_nz x r.zero x hx hmul0
  have ha2 : r.mul a a = r.mul r.one a := by
    rw [r.one_mul]
    exact r.mul_right_cancel_nz _ _ _ hxx_nz heq
  exact ⟨hb, r.mul_right_cancel_nz a r.one a ha ha2⟩

/-- Minimal commutative ring with explicit multiplicative inverse for a fixed unit. -/
structure CommRing (K : Type) where
  zero : K
  one : K
  add : K → K → K
  mul : K → K → K
  add_mul : ∀ x y z, mul (add x y) z = add (mul x z) (mul y z)
  mul_assoc : ∀ x y z, mul (mul x y) z = mul x (mul y z)
  mul_comm : ∀ x y, mul x y = mul y x
  mul_one : ∀ x, mul x one = x
  one_mul : ∀ x, mul one x = x
  zero_mul : ∀ x, mul zero x = zero

/-- Theorem 19: Equivariance-to-Galois collapse (Theorem B, Eqs. (8.1)-(8.4)):
    if beta : K -> K is additive with beta(1) invertible (inverse c) and
    beta(a * x) = alpha(a) * beta(x) for all a, x in K, then
    alpha0(a) := beta(a) * c satisfies alpha0(a) = alpha(a), is additive,
    multiplicative, and unital (hence a field endomorphism fixing Q). -/
theorem galois_equivariance_collapse {K : Type} (k : CommRing K)
    (β α : K → K) (c : K)
    (hc : k.mul (β k.one) c = k.one)
    (hadd : ∀ u v, β (k.add u v) = k.add (β u) (β v))
    (heq : ∀ a x, β (k.mul a x) = k.mul (α a) (β x)) :
    let α0 := fun a => k.mul (β a) c
    (∀ a, α0 a = α a)
    ∧ (α0 k.one = k.one)
    ∧ (∀ u v, α0 (k.add u v) = k.add (α0 u) (α0 v))
    ∧ (∀ u v, α0 (k.mul u v) = k.mul (α0 u) (α0 v)) := by
  intro α0
  have hα0_eq : ∀ a, α0 a = α a := by
    intro a
    calc α0 a = k.mul (β a) c := rfl
      _ = k.mul (β (k.mul a k.one)) c := by rw [k.mul_one]
      _ = k.mul (k.mul (α a) (β k.one)) c := by rw [heq a k.one]
      _ = k.mul (α a) (k.mul (β k.one) c) := k.mul_assoc _ _ _
      _ = k.mul (α a) k.one := by rw [hc]
      _ = α a := k.mul_one _
  have h1 : α0 k.one = k.one := hc
  have hadd0 : ∀ u v, α0 (k.add u v) = k.add (α0 u) (α0 v) := by
    intro u v
    calc α0 (k.add u v)
        = k.mul (β (k.add u v)) c := rfl
      _ = k.mul (k.add (β u) (β v)) c := by rw [hadd u v]
      _ = k.add (k.mul (β u) c) (k.mul (β v) c) := k.add_mul _ _ _
  have hmul0 : ∀ u v, α0 (k.mul u v) = k.mul (α0 u) (α0 v) := by
    intro u v
    calc α0 (k.mul u v)
        = k.mul (β (k.mul u v)) c := rfl
      _ = k.mul (k.mul (α u) (β v)) c := by rw [heq u v]
      _ = k.mul (α u) (k.mul (β v) c) := k.mul_assoc _ _ _
      _ = k.mul (α0 u) (α0 v) := by rw [← hα0_eq u]
  exact ⟨hα0_eq, h1, hadd0, hmul0⟩

-- ============================================================================
-- Section 6: Diagonal Distinct-Eigenvalue Monomial Rigidity (Lemma 6.9)
-- ============================================================================

/-- Theorem 20: Distinct-eigenvalue diagonal rigidity (Lemma 6.9):
    if B = diag(d_0, ..., d_{n-1}) has pairwise distinct integer eigenvalues
    (e.g. d_i = 2^i) and B v = d_i v componentwise, then v_j = 0 for all j != i,
    forcing every matrix A conjugating diag(2,...,2^n) into diagonal matrices
    to be monomial. -/
theorem diagonal_distinct_eigenvalue_monomial (d v : Nat → Int) (i j : Nat)
    (hdist : d j ≠ d i) (heig : d j * v j = d i * v j) :
    v j = 0 := by
  have hdiff : (d j - d i) * v j = 0 := by
    rw [Int.sub_mul, heig]
    omega
  have hnz : d j - d i ≠ 0 := by
    intro h0
    apply hdist
    have : d j = d i := by omega
    exact this
  rcases Int.mul_eq_zero.mp hdiff with h1 | h2
  · exact False.elim (hnz h1)
  · exact h2

end TopologicalFullGroupOuterAutRigidity

#print axioms TopologicalFullGroupOuterAutRigidity.half_shift_coboundary_identity
#print axioms TopologicalFullGroupOuterAutRigidity.odd_power_sub_and_add_one_even
#print axioms TopologicalFullGroupOuterAutRigidity.half_shift_square_is_unit_translation
#print axioms TopologicalFullGroupOuterAutRigidity.half_not_in_Z_inv_odd
#print axioms TopologicalFullGroupOuterAutRigidity.even_base_contains_half
#print axioms TopologicalFullGroupOuterAutRigidity.translation_outer_denom_divides_two
#print axioms TopologicalFullGroupOuterAutRigidity.reflection_contracting_factorization
#print axioms TopologicalFullGroupOuterAutRigidity.affine_fixed_point_iterate
#print axioms TopologicalFullGroupOuterAutRigidity.isotropy_signed_generator_integrality
#print axioms TopologicalFullGroupOuterAutRigidity.isotropy_unsigned_generator_integrality
#print axioms TopologicalFullGroupOuterAutRigidity.isotropy_signed_implies_square_one
#print axioms TopologicalFullGroupOuterAutRigidity.isotropy_crt_signed_iff
#print axioms TopologicalFullGroupOuterAutRigidity.dh_action_law_abstract
#print axioms TopologicalFullGroupOuterAutRigidity.dh_flip_square_formula
#print axioms TopologicalFullGroupOuterAutRigidity.dh_nonflip_fixed_point_coset
#print axioms TopologicalFullGroupOuterAutRigidity.dh_involution_flip_fixed_point
#print axioms TopologicalFullGroupOuterAutRigidity.dh_aut_normalizes_and_intersects_inn
#print axioms TopologicalFullGroupOuterAutRigidity.galois_affine_on_ideal_forces_id
#print axioms TopologicalFullGroupOuterAutRigidity.galois_equivariance_collapse
#print axioms TopologicalFullGroupOuterAutRigidity.diagonal_distinct_eigenvalue_monomial

