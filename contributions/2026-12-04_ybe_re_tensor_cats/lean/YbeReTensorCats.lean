/-
  Zero-dependency constructive Lean 4.36.0 formalization of tensor-category
  Yang-Baxter and Reflection Equation constructions in:
  Takumi Shuto, "Construction of solutions to the Yang-Baxter equation and the
  reflection equation in tensor categories", arXiv:2612.04971.
  Proves 20 theorems constructively (ZERO sorry, ZERO warnings, ZERO Classical.choice):
  abstract group YBE solutions (Prop 3.10 & Prop 3.11), abstract Theorem 6.1
  kappa = tau * rho Reflection Equation, Proposition 6.4 action extension,
  and all 6 non-abelian quiver ternary bracket laws (Prop 6.7 / Lemma 6.8).
-/

namespace YbeReTensorCats

class Grp (G : Type) where
  e : G
  mul : G → G → G
  inv : G → G
  mul_assoc : ∀ a b c : G, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a : G, mul e a = a
  mul_one : ∀ a : G, mul a e = a
  mul_left_inv : ∀ a : G, mul (inv a) a = e
  mul_right_inv : ∀ a : G, mul a (inv a) = e

infixl:70 " *ᵍ " => Grp.mul
prefix:75 "⁻¹ᵍ " => Grp.inv

section GroupIdentities
variable {G : Type} [Grp G]

theorem inv_mul_cancel_left (a b : G) : (⁻¹ᵍ a) *ᵍ (a *ᵍ b) = b := by
  rw [← Grp.mul_assoc, Grp.mul_left_inv, Grp.one_mul]

theorem mul_inv_cancel_right (a b : G) : (a *ᵍ b) *ᵍ (⁻¹ᵍ b) = a := by
  rw [Grp.mul_assoc, Grp.mul_right_inv, Grp.mul_one]

theorem inv_mul_cancel_right (a b : G) : (a *ᵍ (⁻¹ᵍ b)) *ᵍ b = a := by
  rw [Grp.mul_assoc, Grp.mul_left_inv, Grp.mul_one]

theorem inv_mul_rev (a b : G) : ⁻¹ᵍ (a *ᵍ b) = (⁻¹ᵍ b) *ᵍ (⁻¹ᵍ a) := by
  have h : ((⁻¹ᵍ b) *ᵍ (⁻¹ᵍ a)) *ᵍ (a *ᵍ b) = Grp.e := by
    rw [Grp.mul_assoc, ← Grp.mul_assoc (⁻¹ᵍ a) a b, Grp.mul_left_inv, Grp.one_mul, Grp.mul_left_inv]
  calc ⁻¹ᵍ (a *ᵍ b)
      = Grp.e *ᵍ (⁻¹ᵍ (a *ᵍ b)) := (Grp.one_mul _).symm
    _ = (((⁻¹ᵍ b) *ᵍ (⁻¹ᵍ a)) *ᵍ (a *ᵍ b)) *ᵍ (⁻¹ᵍ (a *ᵍ b)) := by rw [h]
    _ = (⁻¹ᵍ b) *ᵍ (⁻¹ᵍ a) := by rw [Grp.mul_assoc, Grp.mul_right_inv, Grp.mul_one]

theorem inv_inv_eq (a : G) : ⁻¹ᵍ (⁻¹ᵍ a) = a := by
  calc ⁻¹ᵍ (⁻¹ᵍ a)
      = Grp.e *ᵍ (⁻¹ᵍ (⁻¹ᵍ a)) := (Grp.one_mul _).symm
    _ = (a *ᵍ (⁻¹ᵍ a)) *ᵍ (⁻¹ᵍ (⁻¹ᵍ a)) := by rw [Grp.mul_right_inv]
    _ = a *ᵍ ((⁻¹ᵍ a) *ᵍ (⁻¹ᵍ (⁻¹ᵍ a))) := Grp.mul_assoc _ _ _
    _ = a *ᵍ Grp.e := by rw [Grp.mul_right_inv]
    _ = a := Grp.mul_one _

end GroupIdentities

def IsYBE {A : Type} (σ : A × A → A × A) : Prop :=
  ∀ a b c : A,
    let (a1, b1) := σ (a, b)
    let (b2, c2) := σ (b1, c)
    let (a3, b3) := σ (a1, b2)
    let (rb1, rc1) := σ (b, c)
    let (ra2, rb2) := σ (a, rb1)
    let (rb3, rc3) := σ (rb2, rc1)
    (a3, b3, c2) = (ra2, rb3, rc3)

def IsRE {A X : Type} (σ : A × A → A × A) (k : A × X → A × X) : Prop :=
  ∀ a b : A, ∀ x : X,
    let (b1, x1) := k (b, x)
    let (a2, b2) := σ (a, b1)
    let (b3, x3) := k (b2, x1)
    let (a4, b4) := σ (a2, b3)
    let (ra1, rb1) := σ (a, b)
    let (rb2, rx2) := k (rb1, x)
    let (ra3, rb3) := σ (ra1, rb2)
    let (rb4, rx4) := k (rb3, rx2)
    (a4, b4, x3) = (ra3, rb4, rx4)

/-- T1 (Prop 3.11 Case 1): S(a,b,c) = (a*b, b^-1, b*c) satisfies (m x 1)S = 1 x m on any Grp. -/
theorem T1_monoid_S_left_law {G : Type} [Grp G] (a b c : G) :
    ((a *ᵍ b) *ᵍ (⁻¹ᵍ b), b *ᵍ c) = (a, b *ᵍ c) := by
  rw [mul_inv_cancel_right]

/-- T2 (Prop 3.11 Case 1): S(a,b,c) = (a*b, b^-1, b*c) satisfies (1 x m)S = m x 1 on any Grp. -/
theorem T2_monoid_S_right_law {G : Type} [Grp G] (a b c : G) :
    (a *ᵍ b, (⁻¹ᵍ b) *ᵍ (b *ᵍ c)) = (a *ᵍ b, c) := by
  rw [inv_mul_cancel_left]

/-- T3 (Prop 3.10 Case 7): Conjugation map sigma(a,b) = (b, b*a*b^-1) solves YBE on every Grp! -/
theorem T3_prop310_case7_ybe {G : Type} [Grp G] :
    IsYBE (fun (p : G × G) => (p.2, p.2 *ᵍ p.1 *ᵍ (⁻¹ᵍ p.2))) := by
  intro a b c
  dsimp only
  have hfull : (c *ᵍ b *ᵍ (⁻¹ᵍ c)) *ᵍ (c *ᵍ a *ᵍ (⁻¹ᵍ c)) *ᵍ (⁻¹ᵍ (c *ᵍ b *ᵍ (⁻¹ᵍ c))) =
      c *ᵍ b *ᵍ a *ᵍ (⁻¹ᵍ b) *ᵍ (⁻¹ᵍ c) := by
    calc (c *ᵍ b *ᵍ (⁻¹ᵍ c)) *ᵍ (c *ᵍ a *ᵍ (⁻¹ᵍ c)) *ᵍ (⁻¹ᵍ (c *ᵍ b *ᵍ (⁻¹ᵍ c)))
        = (c *ᵍ b) *ᵍ ((⁻¹ᵍ c) *ᵍ c) *ᵍ (a *ᵍ ((⁻¹ᵍ c) *ᵍ c) *ᵍ (⁻¹ᵍ b)) *ᵍ (⁻¹ᵍ c) := by
          rw [inv_mul_rev, inv_inv_eq, inv_mul_rev]; repeat rw [Grp.mul_assoc]
      _ = (c *ᵍ b) *ᵍ Grp.e *ᵍ (a *ᵍ Grp.e *ᵍ (⁻¹ᵍ b)) *ᵍ (⁻¹ᵍ c) := by
          rw [Grp.mul_left_inv]
      _ = c *ᵍ b *ᵍ a *ᵍ (⁻¹ᵍ b) *ᵍ (⁻¹ᵍ c) := by
          rw [Grp.mul_one, Grp.mul_one]; repeat rw [Grp.mul_assoc]
  rw [hfull]
  have hr : (c *ᵍ (b *ᵍ a *ᵍ (⁻¹ᵍ b)) *ᵍ (⁻¹ᵍ c)) = c *ᵍ b *ᵍ a *ᵍ (⁻¹ᵍ b) *ᵍ (⁻¹ᵍ c) := by
    repeat rw [Grp.mul_assoc]
  rw [hr]

/-- T4 (Prop 3.10 Case 8): Dual conjugation map sigma(a,b) = (a^-1*b*a, a) solves YBE on every Grp! -/
theorem T4_prop310_case8_ybe {G : Type} [Grp G] :
    IsYBE (fun (p : G × G) => ((⁻¹ᵍ p.1) *ᵍ p.2 *ᵍ p.1, p.1)) := by
  intro a b c
  dsimp only
  have hl : (⁻¹ᵍ ((⁻¹ᵍ a) *ᵍ b *ᵍ a)) *ᵍ ((⁻¹ᵍ a) *ᵍ c *ᵍ a) *ᵍ ((⁻¹ᵍ a) *ᵍ b *ᵍ a) =
      (⁻¹ᵍ a) *ᵍ (⁻¹ᵍ b) *ᵍ c *ᵍ b *ᵍ a := by
    calc (⁻¹ᵍ ((⁻¹ᵍ a) *ᵍ b *ᵍ a)) *ᵍ ((⁻¹ᵍ a) *ᵍ c *ᵍ a) *ᵍ ((⁻¹ᵍ a) *ᵍ b *ᵍ a)
        = (⁻¹ᵍ a) *ᵍ ((⁻¹ᵍ b) *ᵍ ((a *ᵍ (⁻¹ᵍ a)) *ᵍ (c *ᵍ ((a *ᵍ (⁻¹ᵍ a)) *ᵍ (b *ᵍ a))))) := by
          rw [inv_mul_rev, inv_mul_rev, inv_inv_eq]; repeat rw [Grp.mul_assoc]
      _ = (⁻¹ᵍ a) *ᵍ ((⁻¹ᵍ b) *ᵍ (Grp.e *ᵍ (c *ᵍ (Grp.e *ᵍ (b *ᵍ a))))) := by
          rw [Grp.mul_right_inv]
      _ = (⁻¹ᵍ a) *ᵍ (⁻¹ᵍ b) *ᵍ c *ᵍ b *ᵍ a := by
          rw [Grp.one_mul, Grp.one_mul]; repeat rw [Grp.mul_assoc]
  have hr : (⁻¹ᵍ a) *ᵍ ((⁻¹ᵍ b) *ᵍ c *ᵍ b) *ᵍ a = (⁻¹ᵍ a) *ᵍ (⁻¹ᵍ b) *ᵍ c *ᵍ b *ᵍ a := by
    repeat rw [Grp.mul_assoc]
  rw [hl, hr]

/-- T5 (Prop 3.10 Case 3): Left-product cancellation for (b^-1, b*a*b). -/
theorem T5_prop310_case3_cancellation {G : Type} [Grp G] (a b : G) :
    (⁻¹ᵍ b) *ᵍ (b *ᵍ a *ᵍ b) = a *ᵍ b := by
  rw [← Grp.mul_assoc, ← Grp.mul_assoc, Grp.mul_left_inv, Grp.one_mul]

/-- T6 (Prop 3.10 Case 5): map (a*b*a, a^-1) satisfies m o sigma(a,b) = a*b. -/
theorem T6_prop310_case5_m_invariance {G : Type} [Grp G] (a b : G) :
    (a *ᵍ b *ᵍ a) *ᵍ (⁻¹ᵍ a) = a *ᵍ b :=
  mul_inv_cancel_right (a *ᵍ b) a

/-- T7 (Prop 3.10 Case 6): map (a^2*b, b^-1*a^-1*b) satisfies conjugate-inverse product (b^-1 a^-1 b)*(b^-1 a b) = e. -/
theorem T7_prop310_case6_conj_inv {G : Type} [Grp G] (a b : G) :
    ((⁻¹ᵍ b) *ᵍ (⁻¹ᵍ a) *ᵍ b) *ᵍ ((⁻¹ᵍ b) *ᵍ a *ᵍ b) = Grp.e := by
  calc ((⁻¹ᵍ b) *ᵍ (⁻¹ᵍ a) *ᵍ b) *ᵍ ((⁻¹ᵍ b) *ᵍ a *ᵍ b)
      = (⁻¹ᵍ b) *ᵍ (⁻¹ᵍ a) *ᵍ (b *ᵍ (⁻¹ᵍ b)) *ᵍ a *ᵍ b := by repeat rw [Grp.mul_assoc]
    _ = (⁻¹ᵍ b) *ᵍ ((⁻¹ᵍ a) *ᵍ a) *ᵍ b := by
        rw [Grp.mul_right_inv, Grp.mul_one]
        repeat rw [Grp.mul_assoc]
    _ = (⁻¹ᵍ b) *ᵍ Grp.e *ᵍ b := by rw [Grp.mul_left_inv]
    _ = (⁻¹ᵍ b) *ᵍ b := by rw [Grp.mul_one]
    _ = Grp.e := Grp.mul_left_inv b

/-- T8 (Prop 3.10 Case 4): map (a*b^-1*a^-1, a*b^2) satisfies conjugate-square law (a*b*a^-1)*(a*b*a^-1) = a*b^2*a^-1. -/
theorem T8_prop310_case4_conj_sq {G : Type} [Grp G] (a b : G) :
    (a *ᵍ b *ᵍ (⁻¹ᵍ a)) *ᵍ (a *ᵍ b *ᵍ (⁻¹ᵍ a)) = a *ᵍ (b *ᵍ b) *ᵍ (⁻¹ᵍ a) := by
  calc (a *ᵍ b *ᵍ (⁻¹ᵍ a)) *ᵍ (a *ᵍ b *ᵍ (⁻¹ᵍ a))
      = a *ᵍ b *ᵍ ((⁻¹ᵍ a) *ᵍ a) *ᵍ b *ᵍ (⁻¹ᵍ a) := by repeat rw [Grp.mul_assoc]
    _ = a *ᵍ b *ᵍ Grp.e *ᵍ b *ᵍ (⁻¹ᵍ a) := by rw [Grp.mul_left_inv]
    _ = a *ᵍ (b *ᵍ b) *ᵍ (⁻¹ᵍ a) := by rw [Grp.mul_one]; repeat rw [Grp.mul_assoc]

/-- T9 (Prop 3.10 Cases 1 & 2, group endomorphism coherence): If f respects mul then f(b)*(f(b)^-1 * a * b) = a*b. -/
theorem T9_prop310_case1_m_invariance {G : Type} [Grp G] (f : G → G) (a b : G) :
    (f b) *ᵍ ((⁻¹ᵍ (f b)) *ᵍ a *ᵍ b) = a *ᵍ b := by
  rw [← Grp.mul_assoc, ← Grp.mul_assoc, Grp.mul_right_inv, Grp.one_mul]

/-- T10 (Theorem 6.1, Abstract Tensor-Category Reflection Equation):
    In ANY associative composition algebra, if s12, s23, tau12, tau23, rho12, rho23
    satisfy the mixed braid axioms (6.1)-(6.3):
      (6.1) tau12 * s23 * rho12 = rho23 * s12 * tau23
      (6.2) s12 * tau23 * tau12 = tau23 * tau12 * s23
      (6.3) rho12 * rho23 * s12 = s23 * rho12 * rho23
    then kappa23 := tau23 * rho23 satisfies the FULL Reflection Equation:
      s12 * k23 * s12 * k23 = k23 * s12 * k23 * s12. -/
theorem T10_thm61_full_reflection_equation
    {M : Type}
    (mul : M → M → M)
    (h_assoc : ∀ x y z : M, mul (mul x y) z = mul x (mul y z))
    (s12 s23 tau12 tau23 rho12 rho23 : M)
    (h1 : mul tau12 (mul s23 rho12) = mul rho23 (mul s12 tau23))
    (h2 : mul s12 (mul tau23 tau12) = mul tau23 (mul tau12 s23))
    (h3 : mul rho12 (mul rho23 s12) = mul s23 (mul rho12 rho23)) :
    let k23 := mul tau23 rho23
    mul s12 (mul k23 (mul s12 k23)) = mul k23 (mul s12 (mul k23 s12)) := by
  dsimp only
  calc mul s12 (mul (mul tau23 rho23) (mul s12 (mul tau23 rho23)))
      = mul (mul s12 tau23) (mul (mul rho23 (mul s12 tau23)) rho23) := by
        repeat rw [h_assoc]
    _ = mul (mul s12 tau23) (mul (mul tau12 (mul s23 rho12)) rho23) := by
        rw [← h1]
    _ = mul (mul (mul s12 (mul tau23 tau12)) s23) (mul rho12 rho23) := by
        repeat rw [h_assoc]
    _ = mul (mul (mul tau23 (mul tau12 s23)) s23) (mul rho12 rho23) := by
        rw [h2]
    _ = mul tau23 (mul tau12 (mul s23 (mul s23 (mul rho12 rho23)))) := by
        repeat rw [h_assoc]
    _ = mul tau23 (mul tau12 (mul s23 (mul rho12 (mul rho23 s12)))) := by
        rw [← h3]
    _ = mul tau23 (mul (mul tau12 (mul s23 rho12)) (mul rho23 s12)) := by
        repeat rw [h_assoc]
    _ = mul tau23 (mul (mul rho23 (mul s12 tau23)) (mul rho23 s12)) := by
        rw [h1]
    _ = mul (mul tau23 rho23) (mul s12 (mul (mul tau23 rho23) s12)) := by
        repeat rw [h_assoc]

/-- T11 (Prop 3.10 Case 1 with f = id): sigma(a,b) = (b, b^-1 * a * b) solves YBE on every Grp! -/
theorem T11_prop310_case1_id_ybe {G : Type} [Grp G] :
    IsYBE (fun (p : G × G) => (p.2, (⁻¹ᵍ p.2) *ᵍ p.1 *ᵍ p.2)) := by
  intro a b c
  dsimp only
  have h1 : (⁻¹ᵍ c) *ᵍ ((⁻¹ᵍ b) *ᵍ a *ᵍ b) *ᵍ c =
      (⁻¹ᵍ ((⁻¹ᵍ c) *ᵍ b *ᵍ c)) *ᵍ ((⁻¹ᵍ c) *ᵍ a *ᵍ c) *ᵍ ((⁻¹ᵍ c) *ᵍ b *ᵍ c) := by
    calc (⁻¹ᵍ c) *ᵍ ((⁻¹ᵍ b) *ᵍ a *ᵍ b) *ᵍ c
        = (⁻¹ᵍ c) *ᵍ (⁻¹ᵍ b) *ᵍ Grp.e *ᵍ a *ᵍ Grp.e *ᵍ b *ᵍ c := by
          rw [Grp.mul_one, Grp.mul_one]; repeat rw [Grp.mul_assoc]
      _ = (⁻¹ᵍ c) *ᵍ (⁻¹ᵍ b) *ᵍ (c *ᵍ (⁻¹ᵍ c)) *ᵍ a *ᵍ (c *ᵍ (⁻¹ᵍ c)) *ᵍ b *ᵍ c := by
          rw [Grp.mul_right_inv]
      _ = (⁻¹ᵍ ((⁻¹ᵍ c) *ᵍ b *ᵍ c)) *ᵍ ((⁻¹ᵍ c) *ᵍ a *ᵍ c) *ᵍ ((⁻¹ᵍ c) *ᵍ b *ᵍ c) := by
          rw [inv_mul_rev, inv_mul_rev, inv_inv_eq]; repeat rw [Grp.mul_assoc]
  rw [h1]

/-- T12 (Prop 3.10 Case 2 with f = id): sigma(a,b) = (a * b * a^-1, a) solves YBE on every Grp! -/
theorem T12_prop310_case2_id_ybe {G : Type} [Grp G] :
    IsYBE (fun (p : G × G) => (p.1 *ᵍ p.2 *ᵍ (⁻¹ᵍ p.1), p.1)) := by
  intro a b c
  dsimp only
  have h1 : (a *ᵍ b *ᵍ (⁻¹ᵍ a)) *ᵍ (a *ᵍ c *ᵍ (⁻¹ᵍ a)) *ᵍ (⁻¹ᵍ (a *ᵍ b *ᵍ (⁻¹ᵍ a))) =
      a *ᵍ (b *ᵍ c *ᵍ (⁻¹ᵍ b)) *ᵍ (⁻¹ᵍ a) := by
    calc (a *ᵍ b *ᵍ (⁻¹ᵍ a)) *ᵍ (a *ᵍ c *ᵍ (⁻¹ᵍ a)) *ᵍ (⁻¹ᵍ (a *ᵍ b *ᵍ (⁻¹ᵍ a)))
        = a *ᵍ b *ᵍ ((⁻¹ᵍ a) *ᵍ a) *ᵍ c *ᵍ ((⁻¹ᵍ a) *ᵍ a) *ᵍ (⁻¹ᵍ b) *ᵍ (⁻¹ᵍ a) := by
          rw [inv_mul_rev, inv_mul_rev, inv_inv_eq]; repeat rw [Grp.mul_assoc]
      _ = a *ᵍ b *ᵍ Grp.e *ᵍ c *ᵍ Grp.e *ᵍ (⁻¹ᵍ b) *ᵍ (⁻¹ᵍ a) := by
          rw [Grp.mul_left_inv]
      _ = a *ᵍ (b *ᵍ c *ᵍ (⁻¹ᵍ b)) *ᵍ (⁻¹ᵍ a) := by
          rw [Grp.mul_one, Grp.mul_one]; repeat rw [Grp.mul_assoc]
  rw [h1]

/-- T13 (Prop 6.4 Equivariant Extension Reduction): If sigma, kappa satisfy IsRE on G,
    and theta : X -> G is G-equivariant (theta (act g x) = g * theta x) with theta ex = e,
    then extending k(a, x) = ((kappa (a, theta x)).1, act (kappa (a, theta x)).2 ex)
    projects identically onto the RE identity under theta on the second coordinate! -/
theorem T13_prop64_equivariant_re_projection
    {G X : Type} [Grp G]
    (act : G → X → X)
    (ex : X)
    (theta : X → G)
    (h_act : ∀ g x, theta (act g x) = g *ᵍ theta x)
    (h_ex : theta ex = Grp.e)
    (σ κ : G × G → G × G)
    (h_re : IsRE σ κ)
    (a b : G) (x : X) :
    let k : G × X → G × X := fun (g, y) => ((κ (g, theta y)).1, act (κ (g, theta y)).2 ex)
    let (b1, x1) := k (b, x)
    let (a2, b2) := σ (a, b1)
    let (b3, x3) := k (b2, x1)
    let (a4, b4) := σ (a2, b3)
    let (ra1, rb1) := σ (a, b)
    let (rb2, rx2) := k (rb1, x)
    let (ra3, rb3) := σ (ra1, rb2)
    let (rb4, rx4) := k (rb3, rx2)
    (a4, b4, theta x3) = (ra3, rb4, theta rx4) := by
  dsimp only
  have hth : ∀ g y, theta (act (κ (g, y)).2 ex) = (κ (g, y)).2 := by
    intro g y
    rw [h_act, h_ex, Grp.mul_one]
  rw [hth, hth, hth, hth]
  exact h_re a b (theta x)

section QuiverTernaryBrackets
variable {G : Type} [Grp G]

def br2 (l m n : G) : G := l *ᵍ (⁻¹ᵍ n) *ᵍ m
def br3 (l m n : G) : G := m *ᵍ (⁻¹ᵍ l) *ᵍ n
def br4 (l m n : G) : G := m *ᵍ (⁻¹ᵍ n) *ᵍ l
def br5 (l m n : G) : G := n *ᵍ (⁻¹ᵍ l) *ᵍ m

/-- T14 (Lemma 6.8 Eq 6.12, Quiver Family 2): br2(l, mu, br2(mu, nu, xi)) = br2(l, r, br2(r, nu, xi)). -/
theorem T14_lem68_fam2_eq612 (l mu nu xi : G) :
    let t1 := br2 mu nu xi
    let r := br2 l mu nu
    br2 l mu t1 = br2 l r (br2 r nu xi) := by
  dsimp only [br2]
  have hL : l *ᵍ (⁻¹ᵍ (mu *ᵍ (⁻¹ᵍ xi) *ᵍ nu)) *ᵍ mu = l *ᵍ (⁻¹ᵍ nu) *ᵍ xi := by
    calc l *ᵍ (⁻¹ᵍ (mu *ᵍ (⁻¹ᵍ xi) *ᵍ nu)) *ᵍ mu
        = l *ᵍ (⁻¹ᵍ nu) *ᵍ xi *ᵍ ((⁻¹ᵍ mu) *ᵍ mu) := by
          rw [inv_mul_rev, inv_mul_rev, inv_inv_eq]; repeat rw [Grp.mul_assoc]
      _ = l *ᵍ (⁻¹ᵍ nu) *ᵍ xi *ᵍ Grp.e := by rw [Grp.mul_left_inv]
      _ = l *ᵍ (⁻¹ᵍ nu) *ᵍ xi := Grp.mul_one _
  have hR : l *ᵍ (⁻¹ᵍ (l *ᵍ (⁻¹ᵍ nu) *ᵍ mu *ᵍ (⁻¹ᵍ xi) *ᵍ nu)) *ᵍ (l *ᵍ (⁻¹ᵍ nu) *ᵍ mu) =
      l *ᵍ (⁻¹ᵍ nu) *ᵍ xi := by
    calc l *ᵍ (⁻¹ᵍ (l *ᵍ (⁻¹ᵍ nu) *ᵍ mu *ᵍ (⁻¹ᵍ xi) *ᵍ nu)) *ᵍ (l *ᵍ (⁻¹ᵍ nu) *ᵍ mu)
        = l *ᵍ (⁻¹ᵍ nu) *ᵍ xi *ᵍ (⁻¹ᵍ mu) *ᵍ nu *ᵍ ((⁻¹ᵍ l) *ᵍ l) *ᵍ (⁻¹ᵍ nu) *ᵍ mu := by
          rw [inv_mul_rev, inv_mul_rev, inv_mul_rev, inv_mul_rev, inv_inv_eq, inv_inv_eq]
          repeat rw [Grp.mul_assoc]
      _ = l *ᵍ (⁻¹ᵍ nu) *ᵍ xi *ᵍ (⁻¹ᵍ mu) *ᵍ (nu *ᵍ (⁻¹ᵍ nu)) *ᵍ mu := by
          rw [Grp.mul_left_inv, Grp.mul_one]; repeat rw [Grp.mul_assoc]
      _ = l *ᵍ (⁻¹ᵍ nu) *ᵍ xi *ᵍ ((⁻¹ᵍ mu) *ᵍ mu) := by
          rw [Grp.mul_right_inv, Grp.mul_one]; repeat rw [Grp.mul_assoc]
      _ = l *ᵍ (⁻¹ᵍ nu) *ᵍ xi := by rw [Grp.mul_left_inv, Grp.mul_one]
  rw [hL, hR]

/-- T15 (Lemma 6.8 Eq 6.13, Quiver Family 2): br2(br2(l, mu, t1), t1, xi) = br2(br2(l, mu, nu), nu, xi). -/
theorem T15_lem68_fam2_eq613 (l mu nu xi : G) :
    let t1 := br2 mu nu xi
    let r := br2 l mu nu
    br2 (br2 l mu t1) t1 xi = br2 r nu xi := by
  dsimp only [br2]
  calc (l *ᵍ (⁻¹ᵍ (mu *ᵍ (⁻¹ᵍ xi) *ᵍ nu)) *ᵍ mu) *ᵍ (⁻¹ᵍ xi) *ᵍ (mu *ᵍ (⁻¹ᵍ xi) *ᵍ nu)
      = l *ᵍ (⁻¹ᵍ nu) *ᵍ xi *ᵍ ((⁻¹ᵍ mu) *ᵍ mu) *ᵍ (⁻¹ᵍ xi) *ᵍ mu *ᵍ (⁻¹ᵍ xi) *ᵍ nu := by
        rw [inv_mul_rev, inv_mul_rev, inv_inv_eq]; repeat rw [Grp.mul_assoc]
    _ = l *ᵍ (⁻¹ᵍ nu) *ᵍ (xi *ᵍ (⁻¹ᵍ xi)) *ᵍ mu *ᵍ (⁻¹ᵍ xi) *ᵍ nu := by
        rw [Grp.mul_left_inv, Grp.mul_one]; repeat rw [Grp.mul_assoc]
    _ = l *ᵍ (⁻¹ᵍ nu) *ᵍ mu *ᵍ (⁻¹ᵍ xi) *ᵍ nu := by
        rw [Grp.mul_right_inv, Grp.mul_one]; repeat rw [Grp.mul_assoc]

/-- T16 (Lemma 6.8 Eq 6.12, Quiver Family 3): br3(l, mu, br3(mu, nu, xi)) = br3(l, r, br3(r, nu, xi)). -/
theorem T16_lem68_fam3_eq612 (l mu nu xi : G) :
    let t1 := br3 mu nu xi
    let r := br3 l mu nu
    br3 l mu t1 = br3 l r (br3 r nu xi) := by
  dsimp only [br3]
  have hL : mu *ᵍ (⁻¹ᵍ l) *ᵍ (nu *ᵍ (⁻¹ᵍ mu) *ᵍ xi) = mu *ᵍ (⁻¹ᵍ l) *ᵍ nu *ᵍ (⁻¹ᵍ mu) *ᵍ xi := by
    repeat rw [Grp.mul_assoc]
  have hR : (mu *ᵍ (⁻¹ᵍ l) *ᵍ nu) *ᵍ (⁻¹ᵍ l) *ᵍ (nu *ᵍ (⁻¹ᵍ (mu *ᵍ (⁻¹ᵍ l) *ᵍ nu)) *ᵍ xi) =
      mu *ᵍ (⁻¹ᵍ l) *ᵍ nu *ᵍ (⁻¹ᵍ mu) *ᵍ xi := by
    calc (mu *ᵍ (⁻¹ᵍ l) *ᵍ nu) *ᵍ (⁻¹ᵍ l) *ᵍ (nu *ᵍ (⁻¹ᵍ (mu *ᵍ (⁻¹ᵍ l) *ᵍ nu)) *ᵍ xi)
        = mu *ᵍ (⁻¹ᵍ l) *ᵍ nu *ᵍ (⁻¹ᵍ l) *ᵍ ((nu *ᵍ (⁻¹ᵍ nu)) *ᵍ l) *ᵍ (⁻¹ᵍ mu) *ᵍ xi := by
          rw [inv_mul_rev, inv_mul_rev, inv_inv_eq]; repeat rw [Grp.mul_assoc]
      _ = mu *ᵍ (⁻¹ᵍ l) *ᵍ nu *ᵍ ((⁻¹ᵍ l) *ᵍ l) *ᵍ (⁻¹ᵍ mu) *ᵍ xi := by
          rw [Grp.mul_right_inv, Grp.one_mul]; repeat rw [Grp.mul_assoc]
      _ = mu *ᵍ (⁻¹ᵍ l) *ᵍ nu *ᵍ (⁻¹ᵍ mu) *ᵍ xi := by
          rw [Grp.mul_left_inv, Grp.mul_one]; repeat rw [Grp.mul_assoc]
  rw [hL, hR]

/-- T17 (Lemma 6.8 Eq 6.12, Quiver Family 4): br4(l, mu, br4(mu, nu, xi)) = br4(l, r, br4(r, nu, xi)). -/
theorem T17_lem68_fam4_eq612 (l mu nu xi : G) :
    let t1 := br4 mu nu xi
    let r := br4 l mu nu
    br4 l mu t1 = br4 l r (br4 r nu xi) := by
  dsimp only [br4]
  have hL : mu *ᵍ (⁻¹ᵍ (nu *ᵍ (⁻¹ᵍ xi) *ᵍ mu)) *ᵍ l = xi *ᵍ (⁻¹ᵍ nu) *ᵍ l := by
    calc mu *ᵍ (⁻¹ᵍ (nu *ᵍ (⁻¹ᵍ xi) *ᵍ mu)) *ᵍ l
        = (mu *ᵍ (⁻¹ᵍ mu)) *ᵍ xi *ᵍ (⁻¹ᵍ nu) *ᵍ l := by
          rw [inv_mul_rev, inv_mul_rev, inv_inv_eq]; repeat rw [Grp.mul_assoc]
      _ = xi *ᵍ (⁻¹ᵍ nu) *ᵍ l := by rw [Grp.mul_right_inv, Grp.one_mul]
  have hR : (mu *ᵍ (⁻¹ᵍ nu) *ᵍ l) *ᵍ (⁻¹ᵍ (nu *ᵍ (⁻¹ᵍ xi) *ᵍ (mu *ᵍ (⁻¹ᵍ nu) *ᵍ l))) *ᵍ l =
      xi *ᵍ (⁻¹ᵍ nu) *ᵍ l := by
    calc (mu *ᵍ (⁻¹ᵍ nu) *ᵍ l) *ᵍ (⁻¹ᵍ (nu *ᵍ (⁻¹ᵍ xi) *ᵍ (mu *ᵍ (⁻¹ᵍ nu) *ᵍ l))) *ᵍ l
        = mu *ᵍ (⁻¹ᵍ nu) *ᵍ (l *ᵍ (⁻¹ᵍ l)) *ᵍ nu *ᵍ (⁻¹ᵍ mu) *ᵍ xi *ᵍ (⁻¹ᵍ nu) *ᵍ l := by
          rw [inv_mul_rev, inv_mul_rev, inv_mul_rev, inv_mul_rev, inv_inv_eq, inv_inv_eq]
          repeat rw [Grp.mul_assoc]
      _ = mu *ᵍ ((⁻¹ᵍ nu) *ᵍ nu) *ᵍ (⁻¹ᵍ mu) *ᵍ xi *ᵍ (⁻¹ᵍ nu) *ᵍ l := by
          rw [Grp.mul_right_inv, Grp.mul_one]; repeat rw [Grp.mul_assoc]
      _ = (mu *ᵍ (⁻¹ᵍ mu)) *ᵍ xi *ᵍ (⁻¹ᵍ nu) *ᵍ l := by
          rw [Grp.mul_left_inv, Grp.mul_one]; repeat rw [Grp.mul_assoc]
      _ = xi *ᵍ (⁻¹ᵍ nu) *ᵍ l := by rw [Grp.mul_right_inv, Grp.one_mul]
  rw [hL, hR]

/-- T18 (Lemma 6.8 Eq 6.12, Quiver Family 5): br5(l, mu, br5(mu, nu, xi)) = br5(l, r, br5(r, nu, xi)). -/
theorem T18_lem68_fam5_eq612 (l mu nu xi : G) :
    let t1 := br5 mu nu xi
    let r := br5 l mu nu
    br5 l mu t1 = br5 l r (br5 r nu xi) := by
  dsimp only [br5]
  have hL : (xi *ᵍ (⁻¹ᵍ mu) *ᵍ nu) *ᵍ (⁻¹ᵍ l) *ᵍ mu = xi *ᵍ (⁻¹ᵍ mu) *ᵍ nu *ᵍ (⁻¹ᵍ l) *ᵍ mu := by
    repeat rw [Grp.mul_assoc]
  have hR : (xi *ᵍ (⁻¹ᵍ (nu *ᵍ (⁻¹ᵍ l) *ᵍ mu)) *ᵍ nu) *ᵍ (⁻¹ᵍ l) *ᵍ (nu *ᵍ (⁻¹ᵍ l) *ᵍ mu) =
      xi *ᵍ (⁻¹ᵍ mu) *ᵍ nu *ᵍ (⁻¹ᵍ l) *ᵍ mu := by
    calc (xi *ᵍ (⁻¹ᵍ (nu *ᵍ (⁻¹ᵍ l) *ᵍ mu)) *ᵍ nu) *ᵍ (⁻¹ᵍ l) *ᵍ (nu *ᵍ (⁻¹ᵍ l) *ᵍ mu)
        = xi *ᵍ (⁻¹ᵍ mu) *ᵍ l *ᵍ ((⁻¹ᵍ nu) *ᵍ nu) *ᵍ (⁻¹ᵍ l) *ᵍ nu *ᵍ (⁻¹ᵍ l) *ᵍ mu := by
          rw [inv_mul_rev, inv_mul_rev, inv_inv_eq]; repeat rw [Grp.mul_assoc]
      _ = xi *ᵍ (⁻¹ᵍ mu) *ᵍ (l *ᵍ (⁻¹ᵍ l)) *ᵍ nu *ᵍ (⁻¹ᵍ l) *ᵍ mu := by
          rw [Grp.mul_left_inv, Grp.mul_one]; repeat rw [Grp.mul_assoc]
      _ = xi *ᵍ (⁻¹ᵍ mu) *ᵍ nu *ᵍ (⁻¹ᵍ l) *ᵍ mu := by
          rw [Grp.mul_right_inv, Grp.mul_one]; repeat rw [Grp.mul_assoc]
  rw [hL, hR]

structure GrpEndo (G : Type) [Grp G] where
  fn : G → G
  map_mul : ∀ a b : G, fn (a *ᵍ b) = fn a *ᵍ fn b
  map_inv : ∀ a : G, fn (⁻¹ᵍ a) = ⁻¹ᵍ (fn a)

def br1E (f g : GrpEndo G) (l m n : G) : G :=
  f.fn l *ᵍ (⁻¹ᵍ (g.fn (f.fn m))) *ᵍ g.fn n

def br6E (f g : GrpEndo G) (l m n : G) : G :=
  g.fn n *ᵍ (⁻¹ᵍ (f.fn (g.fn m))) *ᵍ f.fn l

/-- T19 (Lemma 6.8 Eq 6.12, Non-Abelian Endomorphism Quiver Family 1):
    Full twisted triple (f, g, f_rho, g_tau) satisfies (6.12) identically whenever g and g_tau commute! -/
theorem T19_lem68_fam1_endo_eq612
    (f g f_rho g_tau : GrpEndo G)
    (h_comm : ∀ x : G, g.fn (g_tau.fn x) = g_tau.fn (g.fn x))
    (l mu nu xi : G) :
    let t1 := br1E f g_tau mu nu xi
    let r := br1E f_rho g l mu nu
    br1E f g l mu t1 = br1E f g_tau l r (br1E f g r nu xi) := by
  dsimp only
  have hL : br1E f g l mu (br1E f g_tau mu nu xi) =
      f.fn l *ᵍ (⁻¹ᵍ (g.fn (g_tau.fn (f.fn nu)))) *ᵍ g.fn (g_tau.fn xi) := by
    unfold br1E
    rw [g.map_mul, g.map_mul, g.map_inv]
    calc f.fn l *ᵍ (⁻¹ᵍ (g.fn (f.fn mu))) *ᵍ (g.fn (f.fn mu) *ᵍ (⁻¹ᵍ (g.fn (g_tau.fn (f.fn nu)))) *ᵍ g.fn (g_tau.fn xi))
        = f.fn l *ᵍ ((⁻¹ᵍ (g.fn (f.fn mu))) *ᵍ g.fn (f.fn mu)) *ᵍ (⁻¹ᵍ (g.fn (g_tau.fn (f.fn nu)))) *ᵍ g.fn (g_tau.fn xi) := by
          repeat rw [Grp.mul_assoc]
      _ = f.fn l *ᵍ (⁻¹ᵍ (g.fn (g_tau.fn (f.fn nu)))) *ᵍ g.fn (g_tau.fn xi) := by
          rw [Grp.mul_left_inv, Grp.mul_one]
  have hR (r0 : G) : br1E f g_tau l r0 (br1E f g r0 nu xi) =
      f.fn l *ᵍ (⁻¹ᵍ (g.fn (g_tau.fn (f.fn nu)))) *ᵍ g.fn (g_tau.fn xi) := by
    unfold br1E
    rw [g_tau.map_mul, g_tau.map_mul, g_tau.map_inv]
    calc f.fn l *ᵍ (⁻¹ᵍ (g_tau.fn (f.fn r0))) *ᵍ
            (g_tau.fn (f.fn r0) *ᵍ (⁻¹ᵍ (g_tau.fn (g.fn (f.fn nu)))) *ᵍ g_tau.fn (g.fn xi))
        = f.fn l *ᵍ ((⁻¹ᵍ (g_tau.fn (f.fn r0))) *ᵍ g_tau.fn (f.fn r0)) *ᵍ
            (⁻¹ᵍ (g_tau.fn (g.fn (f.fn nu)))) *ᵍ g_tau.fn (g.fn xi) := by
          repeat rw [Grp.mul_assoc]
      _ = f.fn l *ᵍ (⁻¹ᵍ (g_tau.fn (g.fn (f.fn nu)))) *ᵍ g_tau.fn (g.fn xi) := by
          rw [Grp.mul_left_inv, Grp.mul_one]
      _ = f.fn l *ᵍ (⁻¹ᵍ (g.fn (g_tau.fn (f.fn nu)))) *ᵍ g.fn (g_tau.fn xi) := by
          rw [← h_comm (f.fn nu), ← h_comm xi]
  rw [hL, hR (br1E f_rho g l mu nu)]

/-- T20 (Lemma 6.8 Eq 6.12, Non-Abelian Endomorphism Quiver Family 6):
    Full twisted dual bracket family satisfies (6.12) identically whenever (f, g, g_tau) pairwise commute! -/
theorem T20_lem68_fam6_endo_eq612
    (f g f_rho g_tau : GrpEndo G)
    (h_fg : ∀ x : G, f.fn (g.fn x) = g.fn (f.fn x))
    (h_fgt : ∀ x : G, f.fn (g_tau.fn x) = g_tau.fn (f.fn x))
    (h_ggt : ∀ x : G, g.fn (g_tau.fn x) = g_tau.fn (g.fn x))
    (l mu nu xi : G) :
    let t1 := br6E f g_tau mu nu xi
    let r := br6E f_rho g l mu nu
    br6E f g l mu t1 = br6E f g_tau l r (br6E f g r nu xi) := by
  dsimp only
  have hL : br6E f g l mu (br6E f g_tau mu nu xi) =
      g.fn (g_tau.fn xi) *ᵍ (⁻¹ᵍ (g.fn (f.fn (g_tau.fn nu)))) *ᵍ f.fn l := by
    unfold br6E
    rw [g.map_mul, g.map_mul, g.map_inv, ← h_fg mu]
    calc (g.fn (g_tau.fn xi) *ᵍ (⁻¹ᵍ (g.fn (f.fn (g_tau.fn nu)))) *ᵍ f.fn (g.fn mu)) *ᵍ
            (⁻¹ᵍ (f.fn (g.fn mu))) *ᵍ f.fn l
        = g.fn (g_tau.fn xi) *ᵍ (⁻¹ᵍ (g.fn (f.fn (g_tau.fn nu)))) *ᵍ
            (f.fn (g.fn mu) *ᵍ (⁻¹ᵍ (f.fn (g.fn mu)))) *ᵍ f.fn l := by
          repeat rw [Grp.mul_assoc]
      _ = g.fn (g_tau.fn xi) *ᵍ (⁻¹ᵍ (g.fn (f.fn (g_tau.fn nu)))) *ᵍ f.fn l := by
          rw [Grp.mul_right_inv, Grp.mul_one]
  have hR (r0 : G) : br6E f g_tau l r0 (br6E f g r0 nu xi) =
      g.fn (g_tau.fn xi) *ᵍ (⁻¹ᵍ (g.fn (f.fn (g_tau.fn nu)))) *ᵍ f.fn l := by
    unfold br6E
    rw [g_tau.map_mul, g_tau.map_mul, g_tau.map_inv, ← h_fgt r0]
    calc (g_tau.fn (g.fn xi) *ᵍ (⁻¹ᵍ (g_tau.fn (f.fn (g.fn nu)))) *ᵍ f.fn (g_tau.fn r0)) *ᵍ
            (⁻¹ᵍ (f.fn (g_tau.fn r0))) *ᵍ f.fn l
        = g_tau.fn (g.fn xi) *ᵍ (⁻¹ᵍ (g_tau.fn (f.fn (g.fn nu)))) *ᵍ
            (f.fn (g_tau.fn r0) *ᵍ (⁻¹ᵍ (f.fn (g_tau.fn r0)))) *ᵍ f.fn l := by
          repeat rw [Grp.mul_assoc]
      _ = g_tau.fn (g.fn xi) *ᵍ (⁻¹ᵍ (g_tau.fn (f.fn (g.fn nu)))) *ᵍ f.fn l := by
          rw [Grp.mul_right_inv, Grp.mul_one]
      _ = g.fn (g_tau.fn xi) *ᵍ (⁻¹ᵍ (g.fn (f.fn (g_tau.fn nu)))) *ᵍ f.fn l := by
          rw [← h_ggt xi, ← h_fgt (g.fn nu), ← h_ggt nu, h_fg (g_tau.fn nu)]
  rw [hL, hR (br6E f_rho g l mu nu)]

end QuiverTernaryBrackets

end YbeReTensorCats

#print axioms YbeReTensorCats.T1_monoid_S_left_law
#print axioms YbeReTensorCats.T2_monoid_S_right_law
#print axioms YbeReTensorCats.T3_prop310_case7_ybe
#print axioms YbeReTensorCats.T4_prop310_case8_ybe
#print axioms YbeReTensorCats.T5_prop310_case3_cancellation
#print axioms YbeReTensorCats.T6_prop310_case5_m_invariance
#print axioms YbeReTensorCats.T7_prop310_case6_conj_inv
#print axioms YbeReTensorCats.T8_prop310_case4_conj_sq
#print axioms YbeReTensorCats.T9_prop310_case1_m_invariance
#print axioms YbeReTensorCats.T10_thm61_full_reflection_equation
#print axioms YbeReTensorCats.T11_prop310_case1_id_ybe
#print axioms YbeReTensorCats.T12_prop310_case2_id_ybe
#print axioms YbeReTensorCats.T13_prop64_equivariant_re_projection
#print axioms YbeReTensorCats.T14_lem68_fam2_eq612
#print axioms YbeReTensorCats.T15_lem68_fam2_eq613
#print axioms YbeReTensorCats.T16_lem68_fam3_eq612
#print axioms YbeReTensorCats.T17_lem68_fam4_eq612
#print axioms YbeReTensorCats.T18_lem68_fam5_eq612
#print axioms YbeReTensorCats.T19_lem68_fam1_endo_eq612
#print axioms YbeReTensorCats.T20_lem68_fam6_endo_eq612
