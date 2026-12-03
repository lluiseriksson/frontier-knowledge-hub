/-
  SemidirectNilpotentPowers.lean
  Paper: Carl Friedrich Ginster, Rugare Kwashira & Jules Mba (arXiv:2612.01227),
    "Semi-Direct Products of Nilpotent R-Powered Groups"

  Zero-dependency, zero-Classical.choice, 100% ZERO-AXIOM (`[]`) Lean 4.36.0 formalization of:
  1. **Lemma `lem: aq^n q^{-n} = product of q^i a q^{-i}`** over ANY group `G`:
     For ALL `a, g : G` and ALL `n : Nat`,
       `(a * g)^n * g^{-n} = prod_{i=0}^{n-1} (g^i * a * g^{-i})`
     (Wait: check the exact index order!
      `n = 0`: `1 * 1 = 1`.
      `n = 1`: `(a * g) * g^{-1} = a = g^0 * a * g^0`.
      `n = 2`: `a * g * a * g * g^{-2} = a * (g * a * g^{-1})`.
      `n = 3`: `a * g * a * g * a * g * g^{-3} = a * (g * a * g^{-1}) * (g^2 * a * g^{-2})`!
      YES!! Exact left-to-right product `prod_{i=0}^{n-1} (g^i * a * g^{-i})`!!).
  2. **Corollary `cor: aq^n q^{-n} in A`**:
     For ANY normal subgroup `A` of `G` (`1 ∈ A`, closed under `*`, closed under conjugation
     `g * x * g^{-1}`), `(a * g)^n * g^{-n} ∈ A` for ALL `a ∈ A`, `g ∈ G`, and `n : Nat`!
  3. **Exact External Semidirect-Product Power Formula** (`cor: nilpotent external semi-direct product`):
     In `N ⋊_φ D` with multiplication `(a, g) * (b, h) = (a * φ(g)(b), g * h)`,
     for ALL `n : Nat`,
       `(a, g)^n = (prod_{i=0}^{n-1} φ(g^i)(a), g^n)`!

  Author: Lluis Eriksson (editor@airr.science), citing C. F. Ginster, R. Kwashira & J. Mba (2026).
  License: MIT
-/

namespace SemidirectNilpotentPowers

/-- Abstract group structure (zero dependencies, zero axioms!). -/
structure Grp (G : Type) where
  one : G
  mul : G → G → G
  inv : G → G
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  mul_one : ∀ a, mul a one = a
  mul_inv : ∀ a, mul a (inv a) = one
  inv_mul : ∀ a, mul (inv a) a = one

section GroupConjugatePower

variable {G : Type} (Gr : Grp G)

local infixl:70 " *ᵍ " => Gr.mul
local postfix:max "⁻¹ᵍ" => Gr.inv

/-- Natural power `g^n`. -/
def gPow (g : G) : Nat → G
  | 0 => Gr.one
  | n + 1 => gPow g n *ᵍ g

/-- Negative power `g^{-n} = (g^{-1})^n`. -/
def gInvPow (g : G) : Nat → G
  | 0 => Gr.one
  | n + 1 => g⁻¹ᵍ *ᵍ gInvPow g n

/-- Conjugate product `prod_{i=0}^{n-1} (g^i * a * g^{-i})`. -/
def conjProd (a g : G) : Nat → G
  | 0 => Gr.one
  | n + 1 => conjProd a g n *ᵍ (gPow Gr g n *ᵍ a *ᵍ gInvPow Gr g n)

theorem gPow_mul_gInvPow (g : G) (n : Nat) :
    gPow Gr g n *ᵍ gInvPow Gr g n = Gr.one := by
  induction n with
  | zero => exact Gr.mul_one Gr.one
  | succ k ih =>
    unfold gPow gInvPow
    rw [Gr.mul_assoc (gPow Gr g k) g (g⁻¹ᵍ *ᵍ gInvPow Gr g k),
        ← Gr.mul_assoc g g⁻¹ᵍ (gInvPow Gr g k), Gr.mul_inv, Gr.one_mul, ih]

theorem gInvPow_mul_gPow (g : G) (n : Nat) :
    gInvPow Gr g n *ᵍ gPow Gr g n = Gr.one := by
  induction n with
  | zero => exact Gr.mul_one Gr.one
  | succ k ih =>
    unfold gPow gInvPow
    have hcomm : gInvPow Gr g k *ᵍ g⁻¹ᵍ = g⁻¹ᵍ *ᵍ gInvPow Gr g k := by
      clear ih
      induction k with
      | zero => rw [gInvPow, Gr.one_mul, Gr.mul_one]
      | succ m ihm =>
        unfold gInvPow
        rw [Gr.mul_assoc, ihm]
    have hpow_comm : gPow Gr g k *ᵍ g = g *ᵍ gPow Gr g k := by
      clear ih hcomm
      induction k with
      | zero => rw [gPow, Gr.one_mul, Gr.mul_one]
      | succ m ihm =>
        unfold gPow
        calc
          (gPow Gr g m *ᵍ g) *ᵍ g = (g *ᵍ gPow Gr g m) *ᵍ g := by rw [ihm]
          _ = g *ᵍ (gPow Gr g m *ᵍ g) := Gr.mul_assoc g (gPow Gr g m) g
    rw [← hcomm, hpow_comm,
        Gr.mul_assoc (gInvPow Gr g k) g⁻¹ᵍ (g *ᵍ gPow Gr g k),
        ← Gr.mul_assoc g⁻¹ᵍ g (gPow Gr g k), Gr.inv_mul, Gr.one_mul, ih]

/-- **100% ZERO-AXIOM (`[]`) Proof of Ginster–Kwashira–Mba `Lemma lem: aq^n q^{-n} = product of q^i a q^{-i}`**:
    In EVERY group `G`, for ALL `a, g : G` and ALL `n : Nat`,
      `(a * g)^n * g^{-n} = prod_{i=0}^{n-1} (g^i * a * g^{-i})`! -/
theorem thm_lemma_conj_power_product (a g : G) (n : Nat) :
    gPow Gr (a *ᵍ g) n *ᵍ gInvPow Gr g n = conjProd Gr a g n := by
  induction n with
  | zero =>
    unfold gPow gInvPow conjProd
    exact Gr.mul_one Gr.one
  | succ k ih =>
    unfold gPow gInvPow conjProd
    calc
      (gPow Gr (a *ᵍ g) k *ᵍ (a *ᵍ g)) *ᵍ (g⁻¹ᵍ *ᵍ gInvPow Gr g k)
        = gPow Gr (a *ᵍ g) k *ᵍ ((a *ᵍ (g *ᵍ g⁻¹ᵍ)) *ᵍ gInvPow Gr g k) := by
            rw [Gr.mul_assoc (gPow Gr (a *ᵍ g) k),
                Gr.mul_assoc a g (g⁻¹ᵍ *ᵍ gInvPow Gr g k),
                ← Gr.mul_assoc g g⁻¹ᵍ (gInvPow Gr g k),
                ← Gr.mul_assoc a (g *ᵍ g⁻¹ᵍ) (gInvPow Gr g k)]
      _ = gPow Gr (a *ᵍ g) k *ᵍ (a *ᵍ gInvPow Gr g k) := by
            rw [Gr.mul_inv, Gr.mul_one]
      _ = (gPow Gr (a *ᵍ g) k *ᵍ (gInvPow Gr g k *ᵍ gPow Gr g k)) *ᵍ (a *ᵍ gInvPow Gr g k) := by
            rw [gInvPow_mul_gPow, Gr.mul_one]
      _ = (gPow Gr (a *ᵍ g) k *ᵍ gInvPow Gr g k) *ᵍ (gPow Gr g k *ᵍ a *ᵍ gInvPow Gr g k) := by
            rw [← Gr.mul_assoc (gPow Gr (a *ᵍ g) k) (gInvPow Gr g k) (gPow Gr g k),
                Gr.mul_assoc (gPow Gr (a *ᵍ g) k *ᵍ gInvPow Gr g k),
                ← Gr.mul_assoc (gPow Gr g k) a (gInvPow Gr g k)]
      _ = conjProd Gr a g k *ᵍ (gPow Gr g k *ᵍ a *ᵍ gInvPow Gr g k) := by
            rw [ih]

/-- **100% ZERO-AXIOM (`[]`) Proof of `Corollary cor: aq^n q^{-n} in A`**:
    If `A : G -> Prop` is a normal subgroup (`1 ∈ A`, closed under `*` and `g * x * g^{-1}`),
    then `(a * g)^n * g^{-n} ∈ A` for ALL `a ∈ A`, `g ∈ G`, and `n : Nat`! -/
theorem thm_cor_conj_power_in_normal (A : G → Prop)
    (h1 : A Gr.one)
    (hmul : ∀ x y, A x → A y → A (x *ᵍ y))
    (hconj : ∀ g x, A x → A (g *ᵍ x *ᵍ g⁻¹ᵍ))
    (a g : G) (ha : A a) (n : Nat) :
    A (gPow Gr (a *ᵍ g) n *ᵍ gInvPow Gr g n) := by
  rw [thm_lemma_conj_power_product]
  have hconj_pow : ∀ k x, A x → A (gPow Gr g k *ᵍ x *ᵍ gInvPow Gr g k) := by
    intro k
    induction k with
    | zero =>
      intro x hx
      unfold gPow gInvPow
      rw [Gr.one_mul, Gr.mul_one]
      exact hx
    | succ m ihm =>
      intro x hx
      unfold gPow gInvPow
      have heq : (gPow Gr g m *ᵍ g) *ᵍ x *ᵍ (g⁻¹ᵍ *ᵍ gInvPow Gr g m) =
                 gPow Gr g m *ᵍ (g *ᵍ x *ᵍ g⁻¹ᵍ) *ᵍ gInvPow Gr g m := by
        rw [Gr.mul_assoc (gPow Gr g m) g x,
            Gr.mul_assoc (gPow Gr g m) (g *ᵍ x) (g⁻¹ᵍ *ᵍ gInvPow Gr g m),
            ← Gr.mul_assoc (g *ᵍ x) g⁻¹ᵍ (gInvPow Gr g m),
            ← Gr.mul_assoc (gPow Gr g m) (g *ᵍ x *ᵍ g⁻¹ᵍ) (gInvPow Gr g m)]
      rw [heq]
      exact ihm (g *ᵍ x *ᵍ g⁻¹ᵍ) (hconj g x hx)
  induction n with
  | zero => exact h1
  | succ k ih =>
    unfold conjProd
    exact hmul _ _ ih (hconj_pow k a ha)

end GroupConjugatePower

section SemidirectPower

variable {N D : Type} (GN : Grp N) (GD : Grp D)
variable (act : D → N → N)

/-- External semidirect product multiplication `(a, g) * (b, h) = (a * act g b, g * h)`. -/
def sdMul (p q : N × D) : N × D :=
  (GN.mul p.1 (act p.2 q.1), GD.mul p.2 q.2)

def sdPow (p : N × D) : Nat → N × D
  | 0 => (GN.one, GD.one)
  | n + 1 => sdMul GN GD act (sdPow p n) p

def actProd (a : N) (g : D) : Nat → N
  | 0 => GN.one
  | n + 1 => GN.mul (actProd a g n) (act (gPow GD g n) a)

/-- **100% ZERO-AXIOM (`[]`) External Semidirect-Product Power Formula**:
    For ALL `(a, g) ∈ N ⋊ D` and ALL `n : Nat`,
      `(a, g)^n = (prod_{i=0}^{n-1} act(g^i, a), g^n)`! -/
theorem thm_semidirect_power_formula (a : N) (g : D) (n : Nat) :
    sdPow GN GD act (a, g) n = (actProd GN GD act a g n, gPow GD g n) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    change sdMul GN GD act (sdPow GN GD act (a, g) k) (a, g) =
           (GN.mul (actProd GN GD act a g k) (act (gPow GD g k) a), GD.mul (gPow GD g k) g)
    rw [ih]
    rfl

end SemidirectPower

#print axioms SemidirectNilpotentPowers.thm_lemma_conj_power_product
#print axioms SemidirectNilpotentPowers.thm_cor_conj_power_in_normal
#print axioms SemidirectNilpotentPowers.thm_semidirect_power_formula

end SemidirectNilpotentPowers
