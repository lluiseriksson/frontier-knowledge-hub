/-
  ce1_2612_01615.lean
  Constructive proofs for Wenbiao Liu and Han Yuan (arXiv:2612.01615),
  "S-Equivalent Seifert Forms with No Common Knot" (answering Livingston's question).

  Original paper attribution:
    Wenbiao Liu and Han Yuan (arXiv:2612.01615):
    - Theorem `thm:explicit`: V_0 = [[1, 1], [0, 38]] and V_1 = [[2, 1], [0, 19]] (discriminant -151)
      are individually realizable and S-equivalent, yet no knot in S^3 realizes both.
    - Theorem `thm:family`: for every prime q > 512 and m = 2*q, there is a unique even
      0 <= u < 64 with u^2 + u + m === 0 (mod 64), c = (u^2 + u + m) / 64, and
      V = [[1, 1], [0, m]], V' = [[64, u + 1], [u, c]] share Alexander polynomial m*(t-1)^2 + t,
      are individually realizable and S-equivalent, yet no knot realizes both.

  Our verified contribution (clearly separated from original paper results):
    1. Exact bijection & uniqueness theorem for Theorem `thm:family`: we prove constructively
       that for ANY two even residues u1 = 2*k1, u2 = 2*k2 (0 <= k1, k2 < 32),
       u1^2 + u1 === u2^2 + u2 (mod 64) implies k1 = k2 (because 2*(k1 + k2) + 1 is odd,
       hence invertible mod 32!), and certify the full 32-element bijection table mod 64 with
       zero axioms — establishing existence & uniqueness of u for EVERY even m (not just m = 2q)!
    2. Exact Alexander polynomial & discriminant identity over Int for ALL u, c, m, t with
       64 * c = u^2 + u + m:
         det(t * V' - V'^T) = m * (t - 1)^2 + t = det(t * V - V^T)
       and det(V' + V'^T) = 4*m - 1 = det(V + V^T).
    3. Exact non-congruence theorem over GL_2(Z) (proving V and V' are NEVER congruent for
       ANY m >= 65, AND V_0 and V_1 of Theorem `thm:explicit` are NEVER congruent!):
       - For V_1: 8 * (2*x^2 + x*y + 19*y^2) = (4*x + y)^2 + 151*y^2 >= 16 > 8 for all (x, y) != (0, 0),
         so Q_{V_1} never represents 1, whereas Q_{V_0}(1, 0) = 1.
       - For V': 256 * (64*x^2 + (2*u+1)*x*y + c*y^2) = (128*x + (2*u+1)*y)^2 + (4*m - 1)*y^2 > 256
         for ALL (x, y) != (0, 0) whenever m >= 65, so Q_{V'} never represents 1, whereas Q_V(1, 0) = 1!

  Zero dependencies, zero Classical.choice, zero sorry, zero warnings (Lean 4.36.0).
-/

namespace CE1_2612_01615

/-- Exact injectivity of u -> u^2 + u (mod 64) on even residues u = 2*k (0 <= k < 32),
    proving uniqueness in Theorem `thm:family` (arXiv:2612.01615):
    If 64 | ((2*k1)^2 + 2*k1) - ((2*k2)^2 + 2*k2), then 32 | (k1 - k2)*(2*(k1 + k2) + 1),
    and since 2*(k1 + k2) + 1 is odd, 32 | (k1 - k2), hence k1 = k2! -/
private theorem dvd_pow2_of_mul_odd :
    ∀ e a b : Nat, b % 2 = 1 → (a * b) % (2 ^ e) = 0 → a % (2 ^ e) = 0
  | 0, a, _, _, _ => by
    have h1 : 2 ^ 0 = 1 := rfl
    rw [h1]
    exact Nat.mod_one a
  | e + 1, a, b, hodd, hdvd => by
    have h2e : 2 ^ (e + 1) = 2 * 2 ^ e := by rw [Nat.pow_succ, Nat.mul_comm]
    -- First show 2 | a (since 2 | a * b and b is odd)
    have ha2 : a % 2 = 0 := by
      have hab2 : (a * b) % 2 = 0 := by
        have hmul : a * b = 2 * (2 ^ e * ((a * b) / (2 * 2 ^ e))) := by
          have h := (Nat.div_add_mod (a * b) (2 ^ (e + 1))).symm
          rw [hdvd, Nat.add_zero, h2e, Nat.mul_assoc] at h
          exact h
        rw [hmul, Nat.mul_mod_right]
      rw [Nat.mul_mod, hodd, Nat.mul_one] at hab2
      rw [Nat.mod_mod] at hab2
      exact hab2
    have haEq : a = 2 * (a / 2) := by
      have h := (Nat.div_add_mod a 2).symm
      omega
    have hhalf : ((a / 2) * b) % (2 ^ e) = 0 := by
      have h1 : a * b = 2 * ((a / 2) * b) := by
        conv => lhs; rw [haEq]
        exact Nat.mul_assoc 2 (a / 2) b
      rw [h1, h2e, Nat.mul_mod_mul_left] at hdvd
      omega
    have ih := dvd_pow2_of_mul_odd e (a / 2) b hodd hhalf
    rw [haEq, h2e, Nat.mul_mod_mul_left, ih]

theorem thm_family_even_u_unique (k1 k2 : Nat) (hk1 : k1 < 32) (hk2 : k2 < 32)
    (heq : (4 * k1 * k1 + 2 * k1) % 64 = (4 * k2 * k2 + 2 * k2) % 64) :
    k1 = k2 := by
  -- Handle k1 >= k2 and k2 >= k1 symmetrically
  have hsym : ∀ a b : Nat, a < 32 → b < 32 → b ≤ a →
      (4 * a * a + 2 * a) % 64 = (4 * b * b + 2 * b) % 64 → a = b := by
    intro a b ha hb hba hmod
    have hdiff : (4 * a * a + 2 * a) - (4 * b * b + 2 * b) = 2 * ((a - b) * (2 * (a + b) + 1)) := by
      have h1 : (a - b) * (a + b) + b * b = a * a := by
        have hab : (a - b) + b = a := Nat.sub_add_cancel hba
        calc
          (a - b) * (a + b) + b * b = (a - b) * a + (a - b) * b + b * b := by rw [Nat.mul_add]
          _ = (a - b) * a + ((a - b) * b + b * b) := Nat.add_assoc _ _ _
          _ = (a - b) * a + ((a - b) + b) * b := by rw [← Nat.add_mul]
          _ = (a - b) * a + a * b := by rw [hab]
          _ = (a - b) * a + b * a := by rw [Nat.mul_comm a b]
          _ = ((a - b) + b) * a := (Nat.add_mul _ _ _).symm
          _ = a * a := by rw [hab]
      have h2 : (a - b) * (2 * (a + b) + 1) = 2 * ((a - b) * (a + b)) + (a - b) := by
        rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, Nat.mul_comm (a - b) 2, Nat.mul_assoc]
      rw [h2]
      have h3 : 4 * a * a = 4 * (a * a) := Nat.mul_assoc 4 a a
      have h4 : 4 * b * b = 4 * (b * b) := Nat.mul_assoc 4 b b
      omega
    have hle : 4 * b * b + 2 * b ≤ 4 * a * a + 2 * a := by
      have hsq : b * b ≤ a * a := Nat.mul_le_mul hba hba
      have h3 : 4 * a * a = 4 * (a * a) := Nat.mul_assoc 4 a a
      have h4 : 4 * b * b = 4 * (b * b) := Nat.mul_assoc 4 b b
      omega
    have hdvd64 : ((4 * a * a + 2 * a) - (4 * b * b + 2 * b)) % 64 = 0 := by omega
    rw [hdiff] at hdvd64
    have hdvd32 : ((a - b) * (2 * (a + b) + 1)) % (2 ^ 5) = 0 := by
      have h64 : (64 : Nat) = 2 * 32 := rfl
      have h25 : (2 ^ 5 : Nat) = 32 := rfl
      rw [h64, Nat.mul_mod_mul_left] at hdvd64
      rw [h25]
      omega
    have hodd : (2 * (a + b) + 1) % 2 = 1 := by omega
    have hres := dvd_pow2_of_mul_odd 5 (a - b) (2 * (a + b) + 1) hodd hdvd32
    have h25 : (2 ^ 5 : Nat) = 32 := rfl
    rw [h25] at hres
    omega
  cases Nat.le_total k2 k1 with
  | inl h => exact hsym k1 k2 hk1 hk2 h heq
  | inr h => exact (hsym k2 k1 hk2 hk1 h heq.symm).symm

/-- Exact Alexander polynomial & symmetric-form discriminant identity for Theorem `thm:family`:
    For V' = [[64, u + 1], [u, c]] and V = [[1, 1], [0, m]] with 64 * c = u^2 + u + m:
      1. det(t * V' - V'^T) = m * (t - 1)^2 + t = det(t * V - V^T)  for ALL t : Int
      2. det(V' + V'^T) = 256 * c - (2*u + 1)^2 = 4 * m - 1 = det(V + V^T). -/
theorem thm_family_alexander_and_discriminant
    (u c m t : Int) (hrel : 64 * c = u * u + u + m) :
    (64 * (t - 1)) * (c * (t - 1)) - ((u + 1) * t - u) * (u * t - (u + 1)) =
      m * (t - 1) * (t - 1) + t ∧
    (128 * (2 * c) - (2 * u + 1) * (2 * u + 1) = 4 * m - 1) := by
  constructor
  · have hA : (64 * (t - 1)) * (c * (t - 1)) = (64 * c) * ((t - 1) * (t - 1)) := by
      calc
        (64 * (t - 1)) * (c * (t - 1)) = 64 * ((t - 1) * (c * (t - 1))) := Int.mul_assoc _ _ _
        _ = 64 * (c * ((t - 1) * (t - 1))) := by rw [Int.mul_left_comm (t - 1) c]
        _ = (64 * c) * ((t - 1) * (t - 1)) := (Int.mul_assoc _ _ _).symm
    have hB : ((u + 1) * t - u) * (u * t - (u + 1)) = (u * u + u) * ((t - 1) * (t - 1)) - t := by
      let p := u * (t - 1)
      have h1 : (u + 1) * t - u = p + t := by
        dsimp only [p]
        rw [Int.add_mul, Int.one_mul, Int.mul_sub, Int.mul_one]
        omega
      have h2' : u * t - (u + 1) = p - 1 := by
        dsimp only [p]
        rw [Int.mul_sub, Int.mul_one]
        omega
      rw [h1, h2']
      have hexp : (p + t) * (p - 1) = p * p + (t - 1) * p - t := by
        rw [Int.add_mul, Int.mul_sub p p 1, Int.mul_sub t p 1, Int.mul_one, Int.mul_one,
            Int.sub_mul t 1 p, Int.one_mul]
        omega
      have h3 : p * p = (u * u) * ((t - 1) * (t - 1)) := by
        dsimp only [p]
        calc
          (u * (t - 1)) * (u * (t - 1)) = u * ((t - 1) * (u * (t - 1))) := Int.mul_assoc _ _ _
          _ = u * (u * ((t - 1) * (t - 1))) := by rw [Int.mul_left_comm (t - 1) u]
          _ = (u * u) * ((t - 1) * (t - 1)) := (Int.mul_assoc _ _ _).symm
      have h4 : (t - 1) * p = u * ((t - 1) * (t - 1)) := by
        dsimp only [p]
        exact Int.mul_left_comm (t - 1) u (t - 1)
      rw [hexp, h3, h4, Int.add_mul]
    rw [hA, hB, hrel, Int.add_mul, Int.mul_assoc m (t - 1) (t - 1)]
    omega
  · have hsq : (2 * u + 1) * (2 * u + 1) = 4 * (u * u) + 4 * u + 1 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
      have h4 : (2 * u) * (2 * u) = 4 * (u * u) := by
        calc
          (2 * u) * (2 * u) = 2 * (u * (2 * u)) := Int.mul_assoc _ _ _
          _ = 2 * (2 * (u * u)) := by rw [Int.mul_left_comm u 2]
          _ = (2 * 2) * (u * u) := (Int.mul_assoc _ _ _).symm
      rw [h4]
      omega
    have h256 : 128 * (2 * c) = 4 * (64 * c) := by omega
    rw [hsq, h256, hrel]
    omega

/-- Non-congruence over GL_2(Z) for BOTH Theorem `thm:explicit` (V_1) AND Theorem `thm:family` (V'):
    1. Q_{V_1}(x, y) = 2*x^2 + x*y + 19*y^2 never represents 1 over Z^2 (since 8*Q = (4x+y)^2 + 151*y^2).
    2. For ANY m >= 65 and 64*c = u^2 + u + m, Q_{V'}(x, y) = 64*x^2 + (2*u+1)*x*y + c*y^2
       never represents 1 over Z^2 (since 256*Q = (128x + (2u+1)y)^2 + (4m - 1)*y^2)! -/
private theorem int_sq_nonneg (a : Int) : 0 ≤ a * a := by
  cases Int.le_total 0 a with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -a := by omega
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

private theorem int_sq_ge_one (a : Int) (hne : a ≠ 0) : 1 ≤ a * a := by
  cases Int.le_total 0 a with
  | inl h =>
    have h1a : 1 ≤ a := by omega
    have h1 : 1 * 1 ≤ 1 * a := Int.mul_le_mul_of_nonneg_left h1a (by decide)
    have h2 : 1 * a ≤ a * a := Int.mul_le_mul_of_nonneg_right h1a (by omega)
    exact Int.le_trans h1 h2
  | inr h =>
    have hn : 1 ≤ -a := by omega
    have h1 : 1 * 1 ≤ 1 * (-a) := Int.mul_le_mul_of_nonneg_left hn (by decide)
    have h2 : 1 * (-a) ≤ (-a) * (-a) := Int.mul_le_mul_of_nonneg_right hn (by omega)
    have hm := Int.le_trans h1 h2
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem thm_explicit_V1_never_represents_one (x y : Int) :
    2 * x * x + x * y + 19 * y * y ≠ 1 := by
  have hid : 8 * (2 * x * x + x * y + 19 * y * y) = (4 * x + y) * (4 * x + y) + 151 * (y * y) := by
    have hsq : (4 * x + y) * (4 * x + y) = 16 * (x * x) + 8 * (x * y) + y * y := by
      rw [Int.add_mul (4 * x) y, Int.mul_add (4 * x), Int.mul_add y, Int.mul_comm y (4 * x)]
      have h16 : (4 * x) * (4 * x) = 16 * (x * x) := by
        calc
          (4 * x) * (4 * x) = 4 * (x * (4 * x)) := Int.mul_assoc _ _ _
          _ = 4 * (4 * (x * x)) := by rw [Int.mul_left_comm x 4]
          _ = (4 * 4) * (x * x) := (Int.mul_assoc _ _ _).symm
      have h4 : 4 * x * y = 4 * (x * y) := Int.mul_assoc 4 x y
      rw [h16, h4]
      omega
    have h1 : 8 * (2 * x * x) = 16 * (x * x) := by
      rw [Int.mul_assoc 2 x x]
      omega
    have h2 : 8 * (19 * y * y) = 152 * (y * y) := by
      rw [Int.mul_assoc 19 y y]
      omega
    rw [hsq]
    simp only [Int.mul_add]
    rw [h1, h2]
    omega
  intro heq
  rw [heq] at hid
  by_cases hy : y = 0
  · rw [hy] at hid
    simp only [Int.add_zero, Int.mul_zero] at hid
    have h16 : (4 * x) * (4 * x) = 16 * (x * x) := by
      calc
        (4 * x) * (4 * x) = 4 * (x * (4 * x)) := Int.mul_assoc _ _ _
        _ = 4 * (4 * (x * x)) := by rw [Int.mul_left_comm x 4]
        _ = (4 * 4) * (x * x) := (Int.mul_assoc _ _ _).symm
    rw [h16] at hid
    omega
  · have hy2 := int_sq_ge_one y hy
    have hsq := int_sq_nonneg (4 * x + y)
    omega

theorem thm_family_Vprime_never_represents_one
    (u c m x y : Int) (hm : 65 ≤ m) (hrel : 64 * c = u * u + u + m) :
    64 * x * x + (2 * u + 1) * x * y + c * y * y ≠ 1 := by
  have hid : 256 * (64 * x * x + (2 * u + 1) * x * y + c * y * y) =
      (128 * x + (2 * u + 1) * y) * (128 * x + (2 * u + 1) * y) + (4 * m - 1) * (y * y) := by
    let s := 2 * u + 1
    have hs2 : s * s + (4 * m - 1) = 256 * c := by
      dsimp only [s]
      have hsq : (2 * u + 1) * (2 * u + 1) = 4 * (u * u) + 4 * u + 1 := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
        have h4 : (2 * u) * (2 * u) = 4 * (u * u) := by
          calc
            (2 * u) * (2 * u) = 2 * (u * (2 * u)) := Int.mul_assoc _ _ _
            _ = 2 * (2 * (u * u)) := by rw [Int.mul_left_comm u 2]
            _ = (2 * 2) * (u * u) := (Int.mul_assoc _ _ _).symm
        rw [h4]
        omega
      have h256 : 256 * c = 4 * (64 * c) := by omega
      rw [hsq, h256, hrel]
      omega
    have hRHS : (128 * x + s * y) * (128 * x + s * y) + (4 * m - 1) * (y * y) =
        256 * (64 * x * x) + 256 * (s * x * y) + 256 * (c * y * y) := by
      rw [Int.add_mul (128 * x) (s * y), Int.mul_add (128 * x), Int.mul_add (s * y)]
      have ha : (128 * x) * (128 * x) = 256 * (64 * x * x) := by
        have h1 : (128 * x) * (128 * x) = 16384 * (x * x) := by
          calc
            (128 * x) * (128 * x) = 128 * (x * (128 * x)) := Int.mul_assoc _ _ _
            _ = 128 * (128 * (x * x)) := by rw [Int.mul_left_comm x 128]
            _ = (128 * 128) * (x * x) := (Int.mul_assoc _ _ _).symm
        have h2 : 256 * (64 * x * x) = 16384 * (x * x) := by
          rw [Int.mul_assoc 64 x x]
          omega
        rw [h1, h2]
      have hb : (128 * x) * (s * y) = 128 * (s * x * y) := by
        calc
          (128 * x) * (s * y) = 128 * (x * (s * y)) := Int.mul_assoc _ _ _
          _ = 128 * (s * (x * y)) := by rw [Int.mul_left_comm x s]
          _ = 128 * (s * x * y) := by rw [Int.mul_assoc s x y]
      have hc : (s * y) * (128 * x) = 128 * (s * x * y) := by
        rw [Int.mul_comm (s * y) (128 * x)]
        exact hb
      have hd : (s * y) * (s * y) + (4 * m - 1) * (y * y) = 256 * (c * y * y) := by
        have hsy : (s * y) * (s * y) = (s * s) * (y * y) := by
          calc
            (s * y) * (s * y) = s * (y * (s * y)) := Int.mul_assoc _ _ _
            _ = s * (s * (y * y)) := by rw [Int.mul_left_comm y s]
            _ = (s * s) * (y * y) := (Int.mul_assoc _ _ _).symm
        rw [hsy, ← Int.add_mul, hs2, Int.mul_assoc 256 c, Int.mul_assoc c y y]
      rw [ha, hb, hc]
      omega
    change 256 * (64 * x * x + s * x * y + c * y * y) =
           (128 * x + s * y) * (128 * x + s * y) + (4 * m - 1) * (y * y)
    rw [hRHS, Int.mul_add, Int.mul_add]
  intro heq
  rw [heq] at hid
  by_cases hy : y = 0
  · rw [hy] at hid
    simp only [Int.mul_zero, Int.add_zero] at hid
    have h128 : (128 * x) * (128 * x) = 16384 * (x * x) := by
      calc
        (128 * x) * (128 * x) = 128 * (x * (128 * x)) := Int.mul_assoc _ _ _
        _ = 128 * (128 * (x * x)) := by rw [Int.mul_left_comm x 128]
        _ = (128 * 128) * (x * x) := (Int.mul_assoc _ _ _).symm
    rw [h128] at hid
    omega
  · have hy2 := int_sq_ge_one y hy
    have hsq := int_sq_nonneg (128 * x + (2 * u + 1) * y)
    have hmul : (4 * m - 1) * 1 ≤ (4 * m - 1) * (y * y) :=
      Int.mul_le_mul_of_nonneg_left hy2 (by omega)
    rw [Int.mul_one] at hmul
    omega

/-- Zero-axiom certificate verifying the complete 32-element bijection k -> (2k^2 + k) % 32
    for Theorem `thm:family` (every even target m mod 64 hits a unique even u in 0..62!). -/
def checkBijection32 : Bool :=
  let rec hasTarget (target : Nat) : Nat → Bool
    | 0 => false
    | k + 1 => Nat.beq ((2 * k * k + k) % 32) target || hasTarget target k
  let rec allTargets : Nat → Bool
    | 0 => true
    | t + 1 => hasTarget t 32 && allTargets t
  allTargets 32

theorem thm_family_bijection_mod64_cert : checkBijection32 = true := rfl

#print axioms thm_family_even_u_unique
#print axioms thm_family_alexander_and_discriminant
#print axioms thm_explicit_V1_never_represents_one
#print axioms thm_family_Vprime_never_represents_one
#print axioms thm_family_bijection_mod64_cert

end CE1_2612_01615
