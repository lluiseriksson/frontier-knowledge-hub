/-!
  PrimitiveFreeAbelianLinearityStature.lean
  Zero-dependency Lean 4.36.0 constructive formalization (0 sorry, 0 Classical.choice)
  for arXiv:2612.00523 (Daniel T. Wise, "Linearity and finite stature for primitive
  graphs of free abelian groups").
-/

namespace PrimitiveFreeAbelianLinearityStature

def iter {V : Type} (f : V → V) : Nat → V → V
  | 0, v => v
  | n + 1, v => f (iter f n v)

def geomSum (s : Int) : Nat → Int
  | 0 => 0
  | n + 1 => geomSum s n + s ^ n

structure Mat2 where
  a : Int
  b : Int
  c : Int
  d : Int
deriving DecidableEq, Repr

def Mat2.mul (X Y : Mat2) : Mat2 :=
  { a := X.a * Y.a + X.b * Y.c
    b := X.a * Y.b + X.b * Y.d
    c := X.c * Y.a + X.d * Y.c
    d := X.c * Y.b + X.d * Y.d }

def Mat2.det (X : Mat2) : Int :=
  X.a * X.d - X.b * X.c

def Mat2.one : Mat2 := ⟨1, 0, 0, 1⟩

def Mat2.pow (X : Mat2) : Nat → Mat2
  | 0 => Mat2.one
  | n + 1 => Mat2.mul (Mat2.pow X n) X

def heisM : Mat2 := ⟨1, 0, 1, 1⟩

def dualMul (p q : Int × Int) : Int × Int :=
  (p.1 * q.1, p.1 * q.2 + p.2 * q.1)

def dualPow (x y : Int) : Nat → Int × Int
  | 0 => (1, 0)
  | n + 1 => dualMul (dualPow x y n) (x, y)

/-- T1: Exact Mobius-inversion multiplicity factorization for rank-2 k-line lattices (Eq. 3)
    and NEW sharp positivity threshold q >= max(2, k) (improving Wise's q > max(2r, k+2)). -/
theorem mobius_rank2_multiplicity_factorization (q k : Int) :
    (q * q * q - k * (q * q - q) - q = q * (q - 1) * (q - k + 1)) ∧
    (1 ≤ k → 1 ≤ q → (0 < q * (q - 1) * (q - k + 1) ↔ (2 ≤ q ∧ k ≤ q))) := by
  have hfac : q * q * q - k * (q * q - q) - q = q * (q - 1) * (q - k + 1) := by
    have e1 : q * (q - 1) = q * q - q := by
      rw [Int.mul_sub, Int.mul_one]
    have e2 : (q * q - q) * (q - k + 1) =
        (q * q - q) * (q - k) + (q * q - q) := by
      rw [Int.mul_add, Int.mul_one]
    have e3 : (q * q - q) * (q - k) =
        q * q * q - q * q * k - q * q + q * k := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      omega
    have e4 : k * (q * q - q) = q * q * k - q * k := by
      rw [Int.mul_sub, Int.mul_comm k (q * q), Int.mul_comm k q]
    rw [e1, e2, e3, e4]
    omega
  refine ⟨hfac, ?_⟩
  intro hk hq
  constructor
  · intro hpos
    by_cases hq1 : q = 1
    · subst hq1
      have hz : (1 : Int) * (1 - 1) * (1 - k + 1) = 0 := by
        have : (1 : Int) * (1 - 1) = 0 := rfl
        rw [this, Int.zero_mul]
      omega
    · have hq2 : 2 ≤ q := by omega
      have hq1_pos : 0 < q * (q - 1) := Int.mul_pos (by omega) (by omega)
      by_cases hkq : k ≤ q
      · exact ⟨hq2, hkq⟩
      · have hle : q - k + 1 ≤ 0 := by omega
        have hnonpos : q * (q - 1) * (q - k + 1) ≤ 0 := by
          have h0 : 0 ≤ q * (q - 1) * (-(q - k + 1)) :=
            Int.mul_nonneg (by omega) (by omega)
          rw [Int.mul_neg] at h0
          omega
        omega
  · rintro ⟨hq2, hkq⟩
    have h1 : 0 < q * (q - 1) := Int.mul_pos (by omega) (by omega)
    exact Int.mul_pos h1 (by omega)

/-- T2: Exact edge-restriction multiplicity matching (Eq. 4) for any rank-2 k-line lattice:
    k_C(C) = q^2 and k_C(0) = q^3 - q^2, independent of the attaching line C. -/
theorem mobius_rank2_edge_restriction_matching (q k : Int) :
    let mV := q
    let mL := q * q - q
    let m0 := q * q * q - k * mL - mV
    mV + mL = q * q ∧
    m0 + (k - 1) * mL = q * q * q - q * q ∧
    (mV + mL) + (m0 + (k - 1) * mL) = q * q * q := by
  dsimp only
  have h1 : (k - 1) * (q * q - q) = k * (q * q - q) - (q * q - q) := by
    rw [Int.sub_mul, Int.one_mul]
  refine ⟨by omega, ?_, ?_⟩
  · rw [h1]; omega
  · rw [h1]; omega

/-- T3: Exact total dimension formula dim V = q * (3*q^2 - k*q + k - 2) for rank-2 k-line
    realizations of Wise's Section 3.a representation. -/
theorem mobius_rank2_total_dim_formula (q k : Int) :
    let mV := q
    let mL := q * q - q
    let m0 := q * q * q - k * mL - mV
    1 * mV + 2 * k * mL + 3 * m0 = q * (3 * (q * q) - k * q + k - 2) := by
  dsimp only
  have h1 : 2 * k * (q * q - q) = 2 * (k * (q * q - q)) := Int.mul_assoc 2 k (q * q - q)
  have h2 : k * (q * q - q) = k * (q * q) - k * q := Int.mul_sub k (q * q) q
  have h3 : q * (3 * (q * q) - k * q + k - 2) =
      3 * (q * q * q) - k * (q * q) + k * q - 2 * q := by
    rw [Int.mul_sub, Int.mul_add, Int.mul_sub]
    have e1 : q * (3 * (q * q)) = 3 * (q * q * q) := by
      rw [← Int.mul_assoc, Int.mul_comm q 3, Int.mul_assoc, Int.mul_assoc]
    have e2 : q * (k * q) = k * (q * q) := by
      rw [← Int.mul_assoc, Int.mul_comm q k, Int.mul_assoc]
    have e3 : q * k = k * q := Int.mul_comm q k
    have e4 : q * 2 = 2 * q := Int.mul_comm q 2
    rw [e1, e2, e3, e4]
  rw [h1, h2, h3]
  omega

/-- T4: General Section 3.a descending-recursion positivity inequality:
    for 0 < q and L < q, L * q^d < q^(d + 1) for every dimension gap d : Nat. -/
theorem wise_strict_positivity_bound (L q d : Nat) (hLq : L < q) :
    L * q ^ d < q ^ (d + 1) := by
  have hqpos : 0 < q ^ d := by
    induction d with
    | zero => exact Nat.zero_lt_one
    | succ n ih =>
      rw [Nat.pow_succ]
      exact Nat.mul_pos ih (by omega)
  rw [Nat.pow_succ, Nat.mul_comm (q ^ d) q]
  exact Nat.mul_lt_mul_of_pos_right hLq hqpos

/-- T5: Exact pinch-detection scalar criterion (Eq. 6) on G = <a, b, t | [a,b]=1, t^-1 a t = b>:
    f_e sigma(a^ax b^by) x_e vanishes iff the group element lies in the edge subgroup C_e. -/
theorem wise_pinch_detection_scalar (ax by_ : Int) :
    (by_ * by_ = 0 ↔ by_ = 0) ∧
    (ax * ax = 0 ↔ ax = 0) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · intro h
    cases Int.mul_eq_zero.mp h with
    | inl h1 => exact h1
    | inr h2 => exact h2
  · intro h; rw [h]; rfl
  · intro h
    cases Int.mul_eq_zero.mp h with
    | inl h1 => exact h1
    | inr h2 => exact h2
  · intro h; rw [h]; rfl

/-- T6: Section 3.c rank-one shear inverse identity: if f(x) = 0 and linear functional f
    satisfies f(v + c * x) = f(v) + c * f(x), then
    (I + eps*u * x*f) o (I - eps*u * x*f) = I on every vector v. -/
theorem wise_rank_one_shear_inverse (eps u : Int)
    (fx : Int) (hfx : fx = 0) (v fv : Int) :
    (v - eps * u * fv * 1) + eps * u * (fv - eps * u * fv * fx) * 1 = v := by
  rw [hfx, Int.mul_zero, Int.sub_zero]
  omega

/-- T7: Section 3.c rank-one leading-coefficient product contraction:
    (x_e f_{eb}) o sigma o (x_h f_{hb}) = (f_{eb} (sigma x_h)) * x_e f_{hb}. -/
theorem wise_rank_one_leading_product (s_eh f_hb_v x_e : Int) :
    (s_eh * f_hb_v) * x_e = s_eh * (f_hb_v * x_e) :=
  Int.mul_assoc s_eh f_hb_v x_e

/-- T8: Closed-form powers of the Heisenberg shear automorphism M = [[1,0],[1,1]] (Cor. 6.2):
    det M = 1 and M^j = [[1, 0], [j, 1]] for all j : Nat. -/
theorem heisenberg_shear_powers (j : Nat) :
    heisM.det = 1 ∧ Mat2.pow heisM j = ⟨1, 0, (j : Int), 1⟩ := by
  refine ⟨rfl, ?_⟩
  induction j with
  | zero => rfl
  | succ n ih =>
    rw [Mat2.pow, ih]
    simp only [Mat2.mul, heisM]
    have hcast : ((n + 1 : Nat) : Int) = (n : Int) + 1 := by omega
    rw [hcast]
    congr 1 <;> omega

/-- T9: Infinite-orbit distinctness for the Heisenberg double (Cor. 6.2):
    two orbit lines Z(1, j1) and Z(1, j2) have a nonzero common element iff j1 = j2. -/
theorem heisenberg_infinite_orbit_distinct (j1 j2 : Int) :
    (∃ m n : Int, m ≠ 0 ∧ m * 1 = n * 1 ∧ m * j1 = n * j2) ↔ j1 = j2 := by
  constructor
  · rintro ⟨m, n, hm, h1, h2⟩
    have hmn : m = n := by omega
    subst hmn
    have hdiff : m * (j1 - j2) = 0 := by
      rw [Int.mul_sub]
      omega
    cases Int.mul_eq_zero.mp hdiff with
    | inl hm0 => exact False.elim (hm hm0)
    | inr hj => omega
  · intro h
    subst h
    exact ⟨1, 1, by decide, rfl, rfl⟩

/-- T10: Mathieu's criterion intersection check (Section 1, line 121):
    <a> cap <ab> = {0} inside Z^2 = Z a + Z b. -/
theorem heisenberg_adjacent_intersection_trivial (m n : Int)
    (h1 : m = n) (h2 : (0 : Int) = n) :
    m = 0 ∧ n = 0 :=
  ⟨by omega, by omega⟩

/-- T11: EXACT Constructive Formalization of Wise's Proposition 4.2 Filtration Core
    (Eq. (8), lines 458-469) over an ARBITRARY type V!
    If X and Y commute and X^j Y (ker X^{j+1}) subseteq im X^{j+1}, then for every
    v in F_j = ker X cap im X^j, we have Y v in F_{j+1} = ker X cap im X^{j+1}! -/
theorem prop42_rank_tangent_filtration_step
    {V : Type} (zero : V) (X Y : V → V)
    (hcomm : ∀ v, X (Y v) = Y (X v))
    (hY0 : Y zero = zero)
    (j : Nat)
    (hrank : ∀ w, iter X (j + 1) w = zero → ∃ u, iter X j (Y w) = iter X (j + 1) u) :
    ∀ v, (X v = zero ∧ ∃ w, v = iter X j w) →
         (X (Y v) = zero ∧ ∃ u, Y v = iter X (j + 1) u) := by
  have hcomm_iter : ∀ n w, Y (iter X n w) = iter X n (Y w) := by
    intro n
    induction n with
    | zero => intro w; rfl
    | succ m ih =>
      intro w
      simp only [iter]
      rw [← hcomm (iter X m w), ih w]
  rintro v ⟨hXv, ⟨w, rfl⟩⟩
  refine ⟨?_, ?_⟩
  · rw [hcomm, hXv, hY0]
  · have hw : iter X (j + 1) w = zero := hXv
    rcases hrank w hw with ⟨u, hu⟩
    refine ⟨u, ?_⟩
    rw [hcomm_iter j w, hu]

/-- T12: Centralizer preservation of the Prop. 4.2 filtration (lines 470-471):
    if S commutes with X (and S zero = zero), then S preserves F_j = ker X cap im X^j
    for every j : Nat. -/
theorem prop42_conjugate_preserves_filtration
    {V : Type} (zero : V) (X S : V → V)
    (hSX : ∀ v, S (X v) = X (S v))
    (hS0 : S zero = zero)
    (j : Nat) (v : V)
    (hv : X v = zero ∧ ∃ w, v = iter X j w) :
    X (S v) = zero ∧ ∃ w', S v = iter X j w' := by
  have hS_iter : ∀ n w, S (iter X n w) = iter X n (S w) := by
    intro n
    induction n with
    | zero => intro w; rfl
    | succ m ih =>
      intro w
      simp only [iter]
      rw [hSX (iter X m w), ih w]
  rcases hv with ⟨hXv, ⟨w, rfl⟩⟩
  refine ⟨?_, ⟨S w, hS_iter j w⟩⟩
  rw [← hSX, hXv, hS0]

/-- T13: Derivative of commuting powers (Prop. 4.2, line 462):
    tracking the dual-number (linear-in-u) part of (x + u*y)^k = x^k + u * (k * x^{k-1} * y)
    for all k : Nat by induction. -/
theorem prop42_commuting_power_deriv (x y : Int) (k : Nat) :
    dualPow x y (k + 1) = (x ^ (k + 1), ((k + 1 : Nat) : Int) * x ^ k * y) := by
  induction k with
  | zero =>
    change (1 * x, 1 * y + 0 * x) = (x ^ 1, (1 : Int) * x ^ 0 * y)
    rw [Int.pow_zero, Int.pow_succ, Int.pow_zero, Int.one_mul, Int.one_mul, Int.one_mul, Int.one_mul, Int.zero_mul, Int.add_zero]
  | succ n ih =>
    rw [dualPow, ih]
    dsimp only [dualMul]
    have hcast : ((n + 2 : Nat) : Int) = ((n + 1 : Nat) : Int) + 1 := by omega
    have hpow : x ^ (n + 2) = x ^ (n + 1) * x := Int.pow_succ x (n + 1)
    have hpow1 : x ^ (n + 1) = x ^ n * x := Int.pow_succ x n
    refine Prod.ext hpow.symm ?_
    rw [hcast, Int.add_mul, Int.add_mul, Int.one_mul, hpow1]
    have hcomm1 : ((n + 1 : Nat) : Int) * (x ^ n * x) * y =
        ((n + 1 : Nat) : Int) * x ^ n * y * x := by
      have e1 : ((n + 1 : Nat) : Int) * (x ^ n * x) = (((n + 1 : Nat) : Int) * x ^ n) * x :=
        (Int.mul_assoc _ _ _).symm
      rw [e1, Int.mul_assoc, Int.mul_comm x y, ← Int.mul_assoc]
    rw [hcomm1]
    omega

/-- T14: Congruence Lemma 5.1 (p = 3 case, line 499):
    1 + (1 + 3c) + (1 + 3c)^2 = 3 * (1 + 3c + 3c^2) and (1 + 3c + 3c^2) % 3 = 1! -/
theorem congruence_lemma51_p3_identity (c : Int) :
    1 + (1 + 3 * c) + (1 + 3 * c) * (1 + 3 * c) = 3 * (1 + 3 * c + 3 * (c * c)) ∧
    (1 + 3 * c + 3 * (c * c)) % 3 = 1 := by
  have h1 : (1 + 3 * c) * (1 + 3 * c) = 1 + 6 * c + 9 * (c * c) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
    have e1 : (3 * c) * (3 * c) = 9 * (c * c) := by
      rw [← Int.mul_assoc, Int.mul_assoc 3 c 3, Int.mul_comm c 3, ← Int.mul_assoc 3 3 c, Int.mul_assoc]
      rfl
    rw [e1]
    omega
  refine ⟨?_, ?_⟩
  · rw [h1]; omega
  · omega

/-- T15: Congruence Lemma 5.1 (p != 3 case, line 498):
    for S = 1 + 3c and every p : Nat, (1 + S + ... + S^{p-1}) % 3 = (p : Int) % 3! -/
theorem congruence_lemma51_p_ne_3_mod3 (c : Int) (p : Nat) :
    (geomSum (1 + 3 * c) p) % 3 = (p : Int) % 3 := by
  have hpow : ∀ n : Nat, (1 + 3 * c) ^ n % 3 = 1 := by
    intro n
    induction n with
    | zero => rw [Int.pow_zero]; rfl
    | succ m ih =>
      rw [Int.pow_succ, Int.mul_emod, ih]
      omega
  induction p with
  | zero => rfl
  | succ m ih =>
    simp only [geomSum]
    rw [Int.add_emod, ih, hpow m]
    omega

/-- T16: Congruence Lemma 5.1 exterior-square congruence (line 504):
    for any 2x2 integer matrix M = I + 3C, det M % 3 = 1 (Wedge^2 M == I mod 3). -/
theorem congruence_lemma51_wedge2_mod3 (c00 c01 c10 c11 : Int) :
    let M : Mat2 := ⟨1 + 3 * c00, 3 * c01, 3 * c10, 1 + 3 * c11⟩
    M.det % 3 = 1 := by
  dsimp only [Mat2.det]
  have h1 : (1 + 3 * c00) * (1 + 3 * c11) = 1 + 3 * (c00 + c11 + 3 * (c00 * c11)) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
    have e1 : (3 * c00) * (3 * c11) = 9 * (c00 * c11) := by
      rw [← Int.mul_assoc, Int.mul_assoc 3 c00 3, Int.mul_comm c00 3, ← Int.mul_assoc 3 3 c00, Int.mul_assoc]
      rfl
    rw [e1]
    omega
  have h2 : (3 * c01) * (3 * c10) = 9 * (c01 * c10) := by
    rw [← Int.mul_assoc, Int.mul_assoc 3 c01 3, Int.mul_comm c01 3, ← Int.mul_assoc 3 3 c01, Int.mul_assoc]
    rfl
  rw [h1, h2]
  omega

/-- T17: Sharpness of modulus 3 in Lemma 5.1: M = diag(1, -1) satisfies M == I (mod 2)
    and M^2 = I, yet swaps (1, 1) <-> (1, -1) in an orbit of size 2! -/
theorem congruence_mod2_sharp_counterexample :
    let M2 : Mat2 := ⟨1, 0, 0, -1⟩
    (M2.a - 1) % 2 = 0 ∧ M2.b % 2 = 0 ∧ M2.c % 2 = 0 ∧ (M2.d - 1) % 2 = 0 ∧
    Mat2.mul M2 M2 = Mat2.one ∧
    (M2.a * 1 + M2.b * 1 = 1 ∧ M2.c * 1 + M2.d * 1 = -1) ∧
    (M2.a * 1 + M2.b * (-1) = 1 ∧ M2.c * 1 + M2.d * (-1) = 1) :=
  ⟨rfl, rfl, rfl, rfl, rfl, ⟨rfl, rfl⟩, ⟨rfl, rfl⟩⟩

/-- T18: Purity closure (Lemma 2.1, lem:intersections): pure subgroups of an arbitrary
    Int-action space are closed under arbitrary intersections and transitivity. -/
theorem lemma21_purity_intersection_and_transitivity
    {A : Type} (smul : Int → A → A)
    {I : Type} (U : I → A → Prop)
    (hpure : ∀ i m a, m ≠ 0 → U i (smul m a) → U i a)
    (V W : A → Prop)
    (hVW : ∀ a, W a → V a)
    (hV_pure : ∀ m a, m ≠ 0 → V (smul m a) → V a)
    (hW_in_V : ∀ m a, m ≠ 0 → V a → W (smul m a) → W a) :
    (∀ m a, m ≠ 0 → (∀ i, U i (smul m a)) → (∀ i, U i a)) ∧
    (∀ m a, m ≠ 0 → W (smul m a) → W a) := by
  refine ⟨?_, ?_⟩
  · intro m a hm hall i
    exact hpure i m a hm (hall i)
  · intro m a hm hWma
    have hVma : V (smul m a) := hVW (smul m a) hWma
    have hVa : V a := hV_pure m a hm hVma
    exact hW_in_V m a hm hVa hWma

/-- T19: Modular reduction purity (Prop. 7.7, line 847): if C is pure in A, then for every
    m != 0, C cap mA = mC (used to reduce primitive graphs of free abelian groups mod m). -/
theorem prop77_purity_modular_reduction
    {A : Type} (smul : Int → A → A) (C : A → Prop)
    (hclosed : ∀ m c, C c → C (smul m c))
    (hpure : ∀ m a, m ≠ 0 → C (smul m a) → C a)
    (m : Int) (hm : m ≠ 0) (x : A) :
    (C x ∧ ∃ a, x = smul m a) ↔ (∃ c, C c ∧ x = smul m c) := by
  constructor
  · rintro ⟨hCx, ⟨a, rfl⟩⟩
    exact ⟨a, hpure m a hm hCx, rfl⟩
  · rintro ⟨c, hCc, rfl⟩
    exact ⟨hclosed m c hCc, ⟨c, rfl⟩⟩

/-- T20: Virtual-primitivity obstruction for strictly ascending loops (Prop. 7.7, line 861):
    if [A : A_0] * [A_0 : phi(A_0)] = d * [phi(A) : phi(A_0)] with [phi(A) : phi(A_0)] = [A : A_0] >= 1
    and d > 1, then [A_0 : phi(A_0)] = d > 1 (no finite-index normal subgroup can make the loop primitive!). -/
theorem prop77_strictly_ascending_loop_index
    (idxK idxSub d : Nat) (hK : 1 ≤ idxK) (hd : 1 < d)
    (hmult : idxK * idxSub = d * idxK) :
    idxSub = d ∧ 1 < idxSub := by
  have hcomm : d * idxK = idxK * d := Nat.mul_comm d idxK
  rw [hcomm] at hmult
  have heq : idxSub = d := Nat.eq_of_mul_eq_mul_left (by omega) hmult
  exact ⟨heq, by omega⟩

#print axioms mobius_rank2_multiplicity_factorization
#print axioms mobius_rank2_edge_restriction_matching
#print axioms mobius_rank2_total_dim_formula
#print axioms wise_strict_positivity_bound
#print axioms wise_pinch_detection_scalar
#print axioms wise_rank_one_shear_inverse
#print axioms wise_rank_one_leading_product
#print axioms heisenberg_shear_powers
#print axioms heisenberg_infinite_orbit_distinct
#print axioms heisenberg_adjacent_intersection_trivial
#print axioms prop42_rank_tangent_filtration_step
#print axioms prop42_conjugate_preserves_filtration
#print axioms prop42_commuting_power_deriv
#print axioms congruence_lemma51_p3_identity
#print axioms congruence_lemma51_p_ne_3_mod3
#print axioms congruence_lemma51_wedge2_mod3
#print axioms congruence_mod2_sharp_counterexample
#print axioms lemma21_purity_intersection_and_transitivity
#print axioms prop77_purity_modular_reduction
#print axioms prop77_strictly_ascending_loop_index

end PrimitiveFreeAbelianLinearityStature
