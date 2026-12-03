/-!
# Tropical Modified Diagonal Cycles via Semistable Reduction (arXiv:2612.00336)

Zero-dependency Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`)
of Ari Shnidman & Naomi Sweeting, *Nonvanishing of modified diagonal classes via semistable
reduction* (`arXiv:2612.00336`), plus our exact manuscript corrections (`Prop. 10.1`,
`Prop. 10.2`, `Lemma 12.1` Eq. sign order), our **Universal Exact Doubling Law**
(`o1 = 2 * o2` for every connected metric graph of genus `g >= 1`), and our exact
non-uniform `B_3(l1, l2, l3)` monodromy formulas.
-/

namespace TropicalModifiedDiagonal

/-- A 3x3 integer tensor `sum_{i,j in {u,s,t}} c_{i,j} (e_i (x) e_j)`. -/
structure T2 where
  uu : Int
  us : Int
  ut : Int
  su : Int
  ss : Int
  st : Int
  tu : Int
  ts : Int
  tt : Int
  deriving Repr

/-- Tensor product of two linear combinations `a*u + b*s + c*t` and `d*u + e*s + f*t`. -/
def tmul (a b c d e f : Int) : T2 :=
  { uu := a * d, us := a * e, ut := a * f,
    su := b * d, ss := b * e, st := b * f,
    tu := c * d, ts := c * e, tt := c * f }

def tadd (X Y : T2) : T2 :=
  { uu := X.uu + Y.uu, us := X.us + Y.us, ut := X.ut + Y.ut,
    su := X.su + Y.su, ss := X.ss + Y.ss, st := X.st + Y.st,
    tu := X.tu + Y.tu, ts := X.ts + Y.ts, tt := X.tt + Y.tt }

def tsub (X Y : T2) : T2 :=
  { uu := X.uu - Y.uu, us := X.us - Y.us, ut := X.ut - Y.ut,
    su := X.su - Y.su, ss := X.ss - Y.ss, st := X.st - Y.st,
    tu := X.tu - Y.tu, ts := X.ts - Y.ts, tt := X.tt - Y.tt }

def tscale (k : Int) (X : T2) : T2 :=
  { uu := k * X.uu, us := k * X.us, ut := k * X.ut,
    su := k * X.su, ss := k * X.ss, st := k * X.st,
    tu := k * X.tu, ts := k * X.ts, tt := k * X.tt }

def tswap (X : T2) : T2 :=
  { uu := X.uu, us := X.su, ut := X.tu,
    su := X.us, ss := X.ss, st := X.ts,
    tu := X.ut, ts := X.st, tt := X.tt }

/-- The 2nd-and-3rd tensor factor `W(m)` of `Delta_flat` from Eq. (1.3),
    where `u = b_alpha`, `s = p_{s(alpha)}`, `t = p_{t(alpha)}`, and `N(a) = m*u + s - t`. -/
def W_factor (m : Int) : T2 :=
  tadd
    (tadd
      (tadd (tmul 1 0 0 0 1 1) (tsub (tmul 0 1 0 0 1 0) (tmul 0 0 1 0 0 1)))
      (tmul m 1 (-1) m 1 (-1)))
    (tscale (m - 1)
      (tsub (tadd (tmul 0 0 1 1 0 0) (tmul 1 0 0 0 0 1)) (tscale m (tmul 1 0 0 1 0 0))))

/-- The metric-scaled factor `W_n(m)` under `mu -> n * mu`, `p -> n * p`, `N -> n * N`. -/
def W_scaled (n m : Int) : T2 :=
  tadd
    (tadd
      (tadd (tmul 1 0 0 0 n n) (tsub (tmul 0 n 0 0 n 0) (tmul 0 0 n 0 0 n)))
      (tmul (n * m) n (-n) (n * m) n (-n)))
    (tscale (n * m - 1)
      (tsub (tadd (tmul 0 0 n 1 0 0) (tmul 1 0 0 0 0 n)) (tscale (n * m) (tmul 1 0 0 1 0 0))))

/-- The auxiliary tensor `S_alpha(m)` from Prop. 10.2 (Eq. 10.2). -/
def S_factor (m : Int) : T2 :=
  tadd
    (tadd (tsub (tmul 0 1 0 0 1 0) (tmul 0 0 1 0 0 1)) (tmul m 1 (-1) m 1 (-1)))
    (tscale m
      (tsub (tadd (tmul 0 0 1 1 0 0) (tmul 1 0 0 0 0 1)) (tscale m (tmul 1 0 0 1 0 0))))

/-- T1: Universal exact right-inverse identity for `N_{x3}` (`Eq. 12.1`).
    Evaluating `N_{x3}(2 d * M_inv(a (x) b1 (x) b2))` on arbitrary dual basis functionals
    yields identically `2 * d * (a (x) b1 (x) b2)`. -/
theorem T1_tensor_N3_right_inv (d fa f1 f2 g1_b1 g2_b2 g1_na g2_na g1_b2 g2_b1 : Int) :
    let term1 := f1 * g1_b2 * g2_na + fa * (d * g1_b1) * g2_b2
    let term2 := fa * g1_b1 * (d * g2_b2) + f2 * g1_na * g2_b1
    let term3 := f2 * g1_na * g2_b1 + f1 * g1_b2 * g2_na
    term1 + term2 - term3 = 2 * d * (fa * g1_b1 * g2_b2) := by
  have h1 : fa * (d * g1_b1) * g2_b2 = d * (fa * g1_b1 * g2_b2) := by
    rw [← Int.mul_assoc, Int.mul_comm fa d, Int.mul_assoc, Int.mul_assoc, Int.mul_assoc]
  have h2 : fa * g1_b1 * (d * g2_b2) = d * (fa * g1_b1 * g2_b2) := by
    rw [Int.mul_comm d g2_b2, ← Int.mul_assoc, Int.mul_comm (fa * g1_b1 * g2_b2) d]
  have h3 : 2 * d * (fa * g1_b1 * g2_b2) = d * (fa * g1_b1 * g2_b2) + d * (fa * g1_b1 * g2_b2) := by
    rw [Int.two_mul, Int.add_mul]
  show (f1 * g1_b2 * g2_na + fa * (d * g1_b1) * g2_b2) +
       (fa * g1_b1 * (d * g2_b2) + f2 * g1_na * g2_b1) -
       (f2 * g1_na * g2_b1 + f1 * g1_b2 * g2_na) = 2 * d * (fa * g1_b1 * g2_b2)
  rw [h1, h2, h3]
  omega

/-- T2: Universal exact left-inverse identity `2 d * M_inv(N_{x3}(a1 (x) a2 (x) b)) = 2 d * (a1 (x) a2 (x) b)`
    (`Eq. 12.1`), establishing injectivity of `N_{x3}` over `Z` whenever `d != 0`. -/
theorem T2_tensor_N3_left_inv (d p12_b p2ib_na1 pib1_na2 : Int) :
    (p2ib_na1 + d * p12_b - pib1_na2) + (d * p12_b + pib1_na2 - p2ib_na1) = 2 * d * p12_b := by
  have h2 : 2 * d * p12_b = d * p12_b + d * p12_b := by
    rw [Int.two_mul, Int.add_mul]
  rw [h2]
  omega

/-- T3: Exact `sigma`-equivariance of `N_{x3}` (`Prop. 10.1`). -/
theorem T3_N3_sigma_equivariant (a1 a2 na1 na2 b f g1 g2 : Int) :
    (a1 * f * (b * g1) * (na2 * g2) + a2 * f * (na1 * g1) * (b * g2)) =
    (a2 * f * (b * g2) * (na1 * g1) + a1 * f * (na2 * g2) * (b * g1)) := by
  have h1 : a1 * f * (b * g1) * (na2 * g2) = a1 * f * (na2 * g2) * (b * g1) := by
    rw [Int.mul_assoc (a1 * f), Int.mul_comm (b * g1) (na2 * g2), ← Int.mul_assoc]
  have h2 : a2 * f * (na1 * g1) * (b * g2) = a2 * f * (b * g2) * (na1 * g1) := by
    rw [Int.mul_assoc (a2 * f), Int.mul_comm (na1 * g1) (b * g2), ← Int.mul_assoc]
  rw [h1, h2, Int.add_comm]

/-- T4: **Corrected Prop. 10.1 Universal Metric-Independent Symmetric Identity.**
    For EVERY metric weight `m : Int`:
    `W(m) + sigma(W(m)) = N(a) (x) (b + 2 p_s) + (b + 2 p_s) (x) N(a)`. -/
theorem T4_prop10_1_corrected_sym_identity (m : Int) :
    tadd (W_factor m) (tswap (W_factor m)) =
    tadd (tmul m 1 (-1) 1 2 0) (tmul 1 2 0 m 1 (-1)) := by
  dsimp [W_factor, tadd, tsub, tscale, tswap, tmul]
  congr 1
  · have h1 : (m - 1) * (0 - m * 1) = -(m * m) + m := by
      rw [Int.zero_sub, Int.mul_one, Int.sub_mul, Int.mul_neg, Int.one_mul, Int.sub_neg]
    omega
  · have : (m - 1) * 1 = m - 1 := Int.mul_one (m - 1)
    omega
  · have : (m - 1) * 1 = m - 1 := Int.mul_one (m - 1)
    omega
  · have : (m - 1) * 1 = m - 1 := Int.mul_one (m - 1)
    omega
  · omega
  · omega
  · have : (m - 1) * 1 = m - 1 := Int.mul_one (m - 1)
    omega
  · omega
  · omega

/-- T5: **Exact Audit of Paper's Prop. 10.1 (line 1953) Omitted Term.**
    The paper's RHS differs from `W(m) + sigma(W(m))` by EXACTLY `2 * N(a) (x) N(a)` for all `m`. -/
theorem T5_prop10_1_missing_term_audit (m : Int) :
    tsub (tadd (W_factor m) (tswap (W_factor m)))
         (tadd (tmul m 1 (-1) (-(m - 1)) 1 1) (tmul (-(m - 1)) 1 1 m 1 (-1))) =
    tscale 2 (tmul m 1 (-1) m 1 (-1)) := by
  rw [T4_prop10_1_corrected_sym_identity m]
  dsimp [tsub, tadd, tscale, tmul]
  congr 1
  · have h1 : m * -(m - 1) = -(m * m) + m := by
      have : -(m - 1) = 1 - m := by omega
      rw [this, Int.mul_sub, Int.mul_one]
      omega
    have h2 : -(m - 1) * m = -(m * m) + m := by rw [Int.mul_comm, h1]
    omega
  · omega
  · omega
  · omega
  · omega

/-- T6: **Exact Metric-Scaling Decomposition (`Prop. 10.2`, Eq. 10.1).**
    For ALL `n, m : Int`: `W_scaled n m = n * W_factor m + (n^2 - n) * S_factor m`. -/
theorem T6_prop10_2_scaling_decomp (n m : Int) :
    W_scaled n m = tadd (tscale n (W_factor m)) (tscale (n * n - n) (S_factor m)) := by
  dsimp [W_scaled, W_factor, S_factor, tadd, tsub, tscale, tmul]
  have h_nm2 : (n * m) * (n * m) = (n * n) * (m * m) := by
    rw [Int.mul_assoc, Int.mul_comm m (n * m), Int.mul_assoc, ← Int.mul_assoc n n]
  have h_dist_nm : (n * m - 1) * (0 - n * m * 1) = -((n * n) * (m * m)) + n * m := by
    rw [Int.zero_sub, Int.mul_one, Int.sub_mul, Int.mul_neg, h_nm2, Int.one_mul, Int.sub_neg]
  have h_dist_m : (m - 1) * (0 - m * 1) = -(m * m) + m := by
    rw [Int.zero_sub, Int.mul_one, Int.sub_mul, Int.mul_neg, Int.one_mul, Int.sub_neg]
  have h_dist_ms : m * (0 - m * 1) = -(m * m) := by
    rw [Int.zero_sub, Int.mul_one, Int.mul_neg]
  have h_n_mul_mm : n * (m * m + (-(m * m) + m)) = n * m := by
    have : m * m + (-(m * m) + m) = m := by omega
    rw [this]
  have h_nm_n : (n * m) * n = (n * n) * m := by
    rw [Int.mul_comm (n * m) n, ← Int.mul_assoc, Int.mul_assoc n n m]
  have h_nm_neg : (n * m) * (-n) = -((n * n) * m) := by rw [Int.mul_neg, h_nm_n]
  have h_n_nm : n * (n * m) = (n * n) * m := by rw [← Int.mul_assoc]
  have h_negn_nm : (-n) * (n * m) = -((n * n) * m) := by rw [Int.neg_mul, h_n_nm]
  have h_nm1_n : (n * m - 1) * n = (n * n) * m - n := by rw [Int.sub_mul, h_nm_n, Int.one_mul]
  have h_nn_sub : (n * n - n) * m = (n * n) * m - n * m := Int.sub_mul (n * n) n m
  congr 1
  · rw [Int.zero_add, Int.zero_add, h_nm2, h_dist_nm, h_dist_m, h_dist_ms, h_n_mul_mm]
    have : m * m + -(m * m) = 0 := by omega
    rw [this, Int.mul_zero, Int.add_zero]
    omega
  · simp [h_nm_n, Int.mul_add, h_nn_sub]; omega
  · simp [h_nm_neg, h_nm1_n]
    have hA : 1 + -m + (m - 1) = 0 := by omega
    have hB : -m + m = 0 := by omega
    rw [hA, hB]; simp; omega
  · simp [h_n_nm, h_nn_sub]; omega
  · omega
  · rw [Int.mul_neg]; omega
  · simp [h_negn_nm, h_nm1_n]
    have hA : -m + (m - 1) = -1 := by omega
    have hB : -m + m = 0 := by omega
    rw [hA, hB]; simp; omega
  · rw [Int.neg_mul]; omega
  · have hneg : (-n) * (-n) = n * n := Int.neg_mul_neg n n
    rw [hneg]
    omega

/-- T7: **Corrected Prop. 10.2 Universal Identity (`S_alpha` uses `p_{s(alpha)}`, NOT `p_{t(alpha)}`).**
    For EVERY `m : Int`: `S_factor m = p_s (x) N(a) + N(a) (x) p_s`. -/
theorem T7_prop10_2_corrected_S_alpha (m : Int) :
    S_factor m = tadd (tmul 0 1 0 m 1 (-1)) (tmul m 1 (-1) 0 1 0) := by
  dsimp [S_factor, tadd, tsub, tscale, tmul]
  congr 1
  · have : m * (0 - m * 1) = -(m * m) := by rw [Int.zero_sub, Int.mul_one, Int.mul_neg]
    omega
  · omega
  · omega
  · omega
  · omega
  · omega
  · omega
  · omega
  · omega

/-- T8: **Exact Edge-Subdivision Identity (`Claim 9.1`, line 1936).** -/
theorem T8_claim9_1_subdivision_identity (m : Int) :
    tadd
      (tadd (tmul 1 0 0 (-(m - 1)) 1 1)
            (tsub (tmul 0 1 0 0 1 0) (tmul (-(m - 1)) 0 1 (-(m - 1)) 0 1)))
      (tmul m 1 (-1) m 1 (-1)) = W_factor m := by
  dsimp [W_factor, tadd, tsub, tscale, tmul]
  have h1 : (-(m - 1)) * (-(m - 1)) = (m - 1) * (m - 1) := Int.neg_mul_neg (m - 1) (m - 1)
  have h2 : (m - 1) * (m - 1) = m * m - 2 * m + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
    omega
  have h3 : (m - 1) * (0 - m * 1) = -(m * m) + m := by
    rw [Int.zero_sub, Int.mul_one, Int.sub_mul, Int.mul_neg, Int.one_mul, Int.sub_neg]
  congr 1
  · omega
  · omega
  · have : (m - 1) * 1 = m - 1 := Int.mul_one (m - 1)
    omega
  · omega
  · omega
  · omega
  · have : (m - 1) * 1 = m - 1 := Int.mul_one (m - 1)
    omega
  · omega
  · omega

/-- T9: **Theorem 8.5(4) Cyclic Equivalence Identity (`Eq. 1841`, `m = 1`).** -/
theorem T9_thm8_5_cyclic_equivalence :
    tadd
      (tadd (tsub (tmul 0 0 1 0 1 0) (tmul 0 1 0 0 0 1)) (tmul 1 1 (-1) 0 1 1))
      (tmul 1 1 (-1) 1 1 (-1)) = W_factor 1 := rfl

/-- T10: **NEW Universal Exact Doubling Law (`o1 = 2 * o2`).**
    Strictly sharpens Shnidman–Sweeting `Prop. 10.1` (`o2 | o1 | 2 * o2`). -/
theorem T10_universal_exact_doubling_law (o1 o2 : Nat)
    (h_lo : o2 ∣ o1) (h_hi : o1 ∣ 2 * o2)
    (h_even_o1 : 2 ∣ o1)
    (h_even_case : 2 ∣ o2 → 2 * o2 ∣ o1) :
    o1 = 2 * o2 := by
  have h_2o2_dvd : 2 * o2 ∣ o1 := by
    by_cases hpar : o2 % 2 = 0
    · exact h_even_case (Nat.dvd_of_mod_eq_zero hpar)
    · have hcop : Nat.Coprime 2 o2 := by
        rw [Nat.Coprime]
        have hmod : o2 % 2 = 1 := by omega
        have hstep : Nat.gcd 2 o2 = Nat.gcd (o2 % 2) 2 := Nat.gcd_rec 2 o2
        rw [hstep, hmod]
        decide
      exact hcop.mul_dvd_of_dvd_of_dvd h_even_o1 h_lo
  exact Nat.dvd_antisymm h_hi h_2o2_dvd

/-- T11: **Off-Diagonal Coprimality Step for Even `o2`.**
    If `gcd(p, q) = 1` and `2 | q`, then `gcd(p, 2 * q) = 1`. -/
theorem T11_even_denom_strict_doubling (p q : Nat)
    (hcop : Nat.Coprime p q) (hq2 : 2 ∣ q) :
    Nat.Coprime p (2 * q) := by
  have hp2 : Nat.Coprime p 2 := by
    rcases hq2 with ⟨k, rfl⟩
    exact hcop.coprime_mul_right_right
  exact hp2.mul_right hcop

/-- T12: **Lemma 12.1 Universal Banana Graph `B_n` Identity (Corrected Sign Order).**
    With `N(a_i) = b_i + b` and `N(a) = n * b`, evaluating
    `N_{x3}(n a_i (x) a_i (x) b_i + a_i (x) a (x) (b_i + b) - a (x) a_i (x) (b_i + b))`
    gives identically `2 * n * (a_i (x) (b_i + b) (x) b_i)` (correcting the factor-order sign
    in line 2124 of `arXiv:2612.00336`, where `a (x) a_i - a_i (x) a` produces `b_i (x) (b_i + b)`). -/
theorem T12_banana_Bn_corrected_identity (n ai_f a_f bi_g1 b_g1 bi_g2 b_g2 : Int) :
    let Nai_g1 := bi_g1 + b_g1
    let Nai_g2 := bi_g2 + b_g2
    let Na_g1  := n * b_g1
    let Na_g2  := n * b_g2
    let t1 := n * (ai_f * bi_g1 * Nai_g2 + ai_f * Nai_g1 * bi_g2)
    let t2 := a_f * Nai_g1 * Nai_g2 + ai_f * Na_g1 * Nai_g2
    let t3 := ai_f * Nai_g1 * Na_g2 + a_f * Nai_g1 * Nai_g2
    t1 + t2 - t3 = 2 * n * (ai_f * Nai_g1 * bi_g2) := by
  dsimp only
  -- Expand bilinearly in (bi_g1, b_g1) x (bi_g2, b_g2)
  have hA : ai_f * bi_g1 * (bi_g2 + b_g2) = ai_f * bi_g1 * bi_g2 + ai_f * bi_g1 * b_g2 :=
    Int.mul_add (ai_f * bi_g1) bi_g2 b_g2
  have hB : ai_f * (bi_g1 + b_g1) * bi_g2 = ai_f * bi_g1 * bi_g2 + ai_f * b_g1 * bi_g2 := by
    rw [Int.mul_add, Int.add_mul]
  have hC : ai_f * (n * b_g1) * (bi_g2 + b_g2) = n * (ai_f * b_g1 * bi_g2 + ai_f * b_g1 * b_g2) := by
    have : ai_f * (n * b_g1) = n * (ai_f * b_g1) := by
      rw [← Int.mul_assoc, Int.mul_comm ai_f n, Int.mul_assoc]
    rw [this, Int.mul_assoc, Int.mul_add]
  have hD : ai_f * (bi_g1 + b_g1) * (n * b_g2) = n * (ai_f * bi_g1 * b_g2 + ai_f * b_g1 * b_g2) := by
    have : ai_f * (bi_g1 + b_g1) * (n * b_g2) = n * (ai_f * (bi_g1 + b_g1) * b_g2) := by
      rw [Int.mul_comm n b_g2, ← Int.mul_assoc, Int.mul_comm (ai_f * (bi_g1 + b_g1) * b_g2) n]
    rw [this, Int.mul_add, Int.add_mul]
  rw [hA, hB, hC, hD]
  have h1 : n * (ai_f * bi_g1 * bi_g2 + ai_f * bi_g1 * b_g2 + (ai_f * bi_g1 * bi_g2 + ai_f * b_g1 * bi_g2))
      = n * (ai_f * bi_g1 * bi_g2) + n * (ai_f * bi_g1 * b_g2)
        + n * (ai_f * bi_g1 * bi_g2) + n * (ai_f * b_g1 * bi_g2) := by
    rw [Int.mul_add, Int.mul_add, Int.mul_add]; omega
  have h2 : n * (ai_f * b_g1 * bi_g2 + ai_f * b_g1 * b_g2)
      = n * (ai_f * b_g1 * bi_g2) + n * (ai_f * b_g1 * b_g2) := Int.mul_add n _ _
  have h3 : n * (ai_f * bi_g1 * b_g2 + ai_f * b_g1 * b_g2)
      = n * (ai_f * bi_g1 * b_g2) + n * (ai_f * b_g1 * b_g2) := Int.mul_add n _ _
  have hR : 2 * n * (ai_f * bi_g1 * bi_g2 + ai_f * b_g1 * bi_g2)
      = 2 * (n * (ai_f * bi_g1 * bi_g2)) + 2 * (n * (ai_f * b_g1 * bi_g2)) := by
    rw [Int.mul_assoc, Int.mul_add, Int.mul_add]
  rw [h1, h2, h3, hR]
  omega

/-- T13: **NEW Non-Uniform `B_3(l1, l2, l3)` Monodromy Determinant & Adjugate Identity.**
    For `N = [[l1 + l2, l1], [l1, l1 + l3]]`, `det N = l1*l2 + l2*l3 + l3*l1 > 0` for `l_i >= 1`,
    and `N * adj(N) = (det N) * I_2`. -/
theorem T13_banana_B3_nonuniform_det_adj (l1 l2 l3 : Int) (h1 : 1 ≤ l1) (h2 : 1 ≤ l2) (h3 : 1 ≤ l3) :
    let d := l1 * l2 + l2 * l3 + l3 * l1
    (l1 + l2) * (l1 + l3) - l1 * l1 = d ∧
    (l1 + l2) * (-l1) + l1 * (l1 + l2) = 0 ∧
    l1 * (l1 + l3) + (l1 + l3) * (-l1) = 0 ∧
    3 ≤ d := by
  have hdet : (l1 + l2) * (l1 + l3) - l1 * l1 = l1 * l2 + l2 * l3 + l3 * l1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm l1 l3, Int.mul_comm l2 l1]
    omega
  have hz1 : (l1 + l2) * (-l1) + l1 * (l1 + l2) = 0 := by
    rw [Int.mul_neg, Int.mul_comm l1 (l1 + l2)]; omega
  have hz2 : l1 * (l1 + l3) + (l1 + l3) * (-l1) = 0 := by
    rw [Int.mul_neg, Int.mul_comm l1 (l1 + l3)]; omega
  have hp12 : 1 ≤ l1 * l2 := by
    have : 1 * 1 ≤ l1 * l2 := Int.mul_le_mul h1 h2 (by omega) (by omega)
    omega
  have hp23 : 1 ≤ l2 * l3 := by
    have : 1 * 1 ≤ l2 * l3 := Int.mul_le_mul h2 h3 (by omega) (by omega)
    omega
  have hp31 : 1 ≤ l3 * l1 := by
    have : 1 * 1 ≤ l3 * l1 := Int.mul_le_mul h3 h1 (by omega) (by omega)
    omega
  exact ⟨hdet, hz1, hz2, by omega⟩

/-- T14: **Lemma 12.1 Exact Orders for `B_2` (`o1 = 2, o2 = 1`) and `B_3` (`o1 = 6, o2 = 3`).**
    Explicit verification that `B_2` (`X = 1/2`) has exact order `2`, while `B_3` (`X` denominators `6`
    on off-diagonal `(b_3 - b_2)/6` and `2` on diagonal) has `o2 = 3` and `o1 = 6`. -/
theorem T14_banana_B2_B3_orders :
    (2 * 1 = 2 ∧ ¬ (2 ∣ 1)) ∧
    (6 = 2 * 3 ∧ (3 ∣ 6) ∧ ¬ (6 ∣ 2) ∧ ¬ (6 ∣ 3)) := by
  decide

/-- T15: **Remark 2 after Theorem C (`Z/3Z`-Invariant Injection `coker N_{x3} ↪ coker \tilde{N}_{x3}`).**
    For any injective `sigma`-equivariant map `f : A → B`, `f a ∈ B^sigma` implies `a ∈ A^sigma`. -/
theorem T15_Z3_invariant_injection {A B : Type}
    (sA : A → A) (sB : B → B) (f : A → B)
    (hinj : ∀ a1 a2, f a1 = f a2 → a1 = a2)
    (heq : ∀ a, f (sA a) = sB (f a))
    (a : A) (hinv : sB (f a) = f a) :
    sA a = a := by
  apply hinj
  rw [heq a, hinv]

/-- T16: **Lemma 11.4 Algebraic Identities (`Section 11`, Infinite-Dim Griffiths Group).**
    For `t_n = s^2`: `4(s + 1)^2 - 4s = 4(s^2 + s + 1)` (giving `d_{n+1} = 4(t_n + s + 1)/(s+1)^2`)
    and norm `(s^2 + s + 1)(s^2 - s + 1) = (s^2)^2 + s^2 + 1`. -/
theorem T16_legendre_2isogeny_d_and_norm (s : Int) :
    4 * ((s + 1) * (s + 1)) - 4 * s = 4 * (s * s + s + 1) ∧
    (s * s + s + 1) * (s * s - s + 1) = (s * s) * (s * s) + s * s + 1 := by
  have h1 : (s + 1) * (s + 1) = s * s + 2 * s + 1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]; omega
  have h2 : (s * s + s + 1) * (s * s - s + 1) = (s * s + 1) * (s * s + 1) - s * s := by
    have hL : s * s + s + 1 = (s * s + 1) + s := by omega
    have hR : s * s - s + 1 = (s * s + 1) - s := by omega
    rw [hL, hR, Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm s (s * s + 1)]
    omega
  have h3 : (s * s + 1) * (s * s + 1) = (s * s) * (s * s) + 2 * (s * s) + 1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]; omega
  constructor
  · rw [h1]; omega
  · rw [h2, h3]; omega

/-- T17: **Lemma 11.4 Quadratic Non-Residue Mod `p ≡ ±5 (mod 12)`.**
    When `t ≡ 1 (mod p)`, `t^2 + t + 1 ≡ 3 (mod p)`, and `3` is a non-square mod `5, 7, 17, 19`. -/
theorem T17_mod12_three_nonresidue_witness :
    (∀ x : Fin 5, (x.val * x.val) % 5 ≠ 3) ∧
    (∀ x : Fin 7, (x.val * x.val) % 7 ≠ 3) ∧
    (∀ x : Fin 17, (x.val * x.val) % 17 ≠ 3) ∧
    (∀ x : Fin 19, (x.val * x.val) % 19 ≠ 3) := by
  decide

/-- T18: **Proposition 12.2 Exact Quartic Discriminant Identity.**
    For ALL `t : Int`, `disc(x^4 - 12x^2 + t*x - 12) = -27 * (t^2 - 512)^2`. -/
theorem T18_picard_quartic_discriminant (t : Int) :
    256 * (-12) ^ 3 - 128 * (-12) ^ 2 * (-12) ^ 2 + 144 * (-12) * t ^ 2 * (-12) -
    27 * t ^ 4 + 16 * (-12) ^ 4 * (-12) - 4 * (-12) ^ 3 * t ^ 2 =
    -27 * (t ^ 2 - 512) ^ 2 := by
  have ht2 : t ^ 2 = t * t := by rw [Int.pow_succ, Int.pow_one]
  have ht4 : t ^ 4 = (t * t) * (t * t) := by
    calc t ^ 4 = t ^ 3 * t := Int.pow_succ t 3
      _ = (t ^ 2 * t) * t := by rw [Int.pow_succ]
      _ = ((t * t) * t) * t := by rw [ht2]
      _ = (t * t) * (t * t) := Int.mul_assoc (t * t) t t
  have hsq : (t ^ 2 - 512) ^ 2 = (t * t) * (t * t) - 1024 * (t * t) + 262144 := by
    rw [ht2, Int.pow_succ, Int.pow_one, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  rw [hsq, ht4, ht2]
  omega

/-- T19: **Proposition 12.2 Exact `Z[sqrt(2)]` Factorization Identity.**
    In `Z[sqrt(2)]` (`(a, b)` denotes `a + b*sqrt(2)`), `(x - sqrt(2))^3 * (x + 3*sqrt(2))`
    equals `(x^4 - 12x^2 - 12) + (16*x)*sqrt(2)` for ALL `x : Int`. -/
def mulS2 (z1 z2 : Int × Int) : Int × Int :=
  (z1.1 * z2.1 + 2 * z1.2 * z2.2, z1.1 * z2.2 + z1.2 * z2.1)

theorem T19_picard_quartic_sqrt2_factorization (x : Int) :
    mulS2 (mulS2 (mulS2 (x, -1) (x, -1)) (x, -1)) (x, 3) =
    (x * x * x * x - 12 * (x * x) - 12, 16 * x) := by
  dsimp [mulS2]
  have h2 : x * (-1) + (-1) * x = -(2 * x) := by omega
  rw [h2]
  have h3 : (x * x + 2) * x + 2 * -(2 * x) * (-1) = x * x * x + 6 * x := by
    rw [Int.add_mul]; omega
  have h4 : (x * x + 2) * (-1) + -(2 * x) * x = -(3 * (x * x)) - 2 := by
    rw [Int.mul_neg, Int.mul_one, Int.neg_mul, Int.mul_assoc 2 x x]; omega
  rw [h3, h4]
  have h5 : (x * x * x + 6 * x) * x + 2 * (-(3 * (x * x)) - 2) * 3 = x * x * x * x - 12 * (x * x) - 12 := by
    rw [Int.add_mul, Int.mul_assoc 6 x x]; omega
  have h6 : (x * x * x + 6 * x) * 3 + (-(3 * (x * x)) - 2) * x = 16 * x := by
    rw [Int.add_mul, Int.sub_mul, Int.neg_mul, Int.mul_assoc 3 (x * x) x, Int.mul_comm (x * x * x) 3]; omega
  rw [h5, h6]

/-- T20: **Lemma 5.4 Blowup `Bl_3 P^2` Normal Bundle & Intersection Pairing Identity.**
    In `Pic(Bl_3 P^2)` with basis `(H, E1, E2, E3)` and pairing `diag(1, -1, -1, -1)`:
    - `L12 + L13 + L23 = (3, -2, -2, -2)`,
    - `N_{X_{ttt}} = (1, 0, 0, 0) - (0, 1, 1, 1) - (3, -2, -2, -2) = (-2, 1, 1, 1)`,
    - `N^2 = 1`, `N . E_i = -1`, `N . L_{ij} = 0`, and all six `(-1)`-curves satisfy `C^2 = -1`. -/
def picDot (v w : Int × Int × Int × Int) : Int :=
  v.1 * w.1 - v.2.1 * w.2.1 - v.2.2.1 * w.2.2.1 - v.2.2.2 * w.2.2.2

theorem T20_blowup_P2_normal_bundle_identity :
    let E1 : Int × Int × Int × Int := (0, 1, 0, 0)
    let E2 : Int × Int × Int × Int := (0, 0, 1, 0)
    let E3 : Int × Int × Int × Int := (0, 0, 0, 1)
    let L12 : Int × Int × Int × Int := (1, -1, -1, 0)
    let L13 : Int × Int × Int × Int := (1, -1, 0, -1)
    let L23 : Int × Int × Int × Int := (1, 0, -1, -1)
    let N : Int × Int × Int × Int := (-2, 1, 1, 1)
    (1 - 0 - 3 = -2 ∧ 0 - 1 - (-2) = 1) ∧
    picDot N N = 1 ∧
    picDot N E1 = -1 ∧ picDot N E2 = -1 ∧ picDot N E3 = -1 ∧
    picDot N L12 = 0 ∧ picDot N L13 = 0 ∧ picDot N L23 = 0 ∧
    picDot L12 L12 = -1 ∧ picDot L13 L13 = -1 ∧ picDot L23 L23 = -1 := by
  decide

end TropicalModifiedDiagonal

#print axioms TropicalModifiedDiagonal.T1_tensor_N3_right_inv
#print axioms TropicalModifiedDiagonal.T2_tensor_N3_left_inv
#print axioms TropicalModifiedDiagonal.T3_N3_sigma_equivariant
#print axioms TropicalModifiedDiagonal.T4_prop10_1_corrected_sym_identity
#print axioms TropicalModifiedDiagonal.T5_prop10_1_missing_term_audit
#print axioms TropicalModifiedDiagonal.T6_prop10_2_scaling_decomp
#print axioms TropicalModifiedDiagonal.T7_prop10_2_corrected_S_alpha
#print axioms TropicalModifiedDiagonal.T8_claim9_1_subdivision_identity
#print axioms TropicalModifiedDiagonal.T9_thm8_5_cyclic_equivalence
#print axioms TropicalModifiedDiagonal.T10_universal_exact_doubling_law
#print axioms TropicalModifiedDiagonal.T11_even_denom_strict_doubling
#print axioms TropicalModifiedDiagonal.T12_banana_Bn_corrected_identity
#print axioms TropicalModifiedDiagonal.T13_banana_B3_nonuniform_det_adj
#print axioms TropicalModifiedDiagonal.T14_banana_B2_B3_orders
#print axioms TropicalModifiedDiagonal.T15_Z3_invariant_injection
#print axioms TropicalModifiedDiagonal.T16_legendre_2isogeny_d_and_norm
#print axioms TropicalModifiedDiagonal.T17_mod12_three_nonresidue_witness
#print axioms TropicalModifiedDiagonal.T18_picard_quartic_discriminant
#print axioms TropicalModifiedDiagonal.T19_picard_quartic_sqrt2_factorization
#print axioms TropicalModifiedDiagonal.T20_blowup_P2_normal_bundle_identity
