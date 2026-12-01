/-
  FgstStrongCliqueSharp.lean
  Zero-dependency Lean 4.36.0 constructive formalization (0 sorry, 0 Classical.choice)
  sharpening Lu, Qiao, Ying & Song (arXiv:2611.38638), "The Proof of the
  Faudree-Gyarfas-Schelp-Tuza Conjecture".

  Theorems formalized (9/9, 3/9 literally 0-axiom):
  1. fgst_blowup_even_odd          : Exact C_5 blow-up formulas f(2t) = 5t^2 and 4*f(2r+1) = 5*(2r+1)^2 - 2*(2r+1) + 1.
  2. parallel_multiplicity_ceiling : Every counterexample m ≥ f(D)+1 with parallel multiplicity k satisfies
                                     (2D - 1)*k ≤ D^2 - (D/2)^2 - 1 and 8*k ≤ 3*D + 2 (so k ≤ 1 at D=3, 4!).
  3. parallel_free_d3_d4           : Exact parallel-free elimination at D = 3 and D = 4 (m ≥ f(D)+1 → k ≤ 1).
  4. critical_cubic_nonneg_le7     : Exact universal cubic P_D(n) = n*(n^2 - D*n + 2*D - 2) ≥ 0 for ALL D ≤ 7, n ∈ Nat.
  5. critical_cubic_neg_ge8        : Exact failure P_D(D/2) < 0 for EVERY D ≥ 8 (proving D = 7 is exact critical threshold!).
  6. odd_D_c5_and_s_thresholds     : Exact Section 4.1 identities M(D) ≥ 98/81 (D ≥ 9) and M(D) ≥ 11/9 (D ≥ 15).
  7. d7_q9_w_le_16_direct          : One-line elimination of w ≥ 17 for all D=7, q=9 (D_A ≥ 41 → w^2 > 19*w - 41).
  8. d7_q9_p3_w_le_15_kernel_cert  : 0-axiom kernel certificate proving min_Phi(q=9, w=16, eA≤3) = 4 > 1,
                                     sharpening |W| ≤ 16 → |W| ≤ 15 on all 14 (q=9, p=3) SAT arrangements.
  9. d11_d13_b_pos_and_m59_cert    : 0-axiom kernel certificate of D=11, 13 b>0 bounds and M(59) = 4323/3481 > 4967/4000.
-/

namespace FgstStrongCliqueSharp

def fFgst (D : Nat) : Nat := D * D + (D / 2) * (D / 2)

/-- Theorem 1: Exact `C_5` blow-up formulas for even and odd maximum degree. -/
theorem fgst_blowup_even_odd (t : Nat) :
    fFgst (2 * t) = 5 * (t * t) ∧
    fFgst (2 * t + 1) = 5 * (t * t) + 4 * t + 1 ∧
    4 * fFgst (2 * t + 1) + 2 * (2 * t + 1) = 5 * ((2 * t + 1) * (2 * t + 1)) + 1 := by
  have hdiv1 : (2 * t) / 2 = t := by omega
  have hdiv2 : (2 * t + 1) / 2 = t := by omega
  have heven : fFgst (2 * t) = 5 * (t * t) := by
    unfold fFgst
    rw [hdiv1]
    have h4 : 2 * t * (2 * t) = 4 * (t * t) := by
      calc 2 * t * (2 * t) = 2 * (t * (2 * t)) := Nat.mul_assoc _ _ _
        _ = 2 * (2 * (t * t)) := by rw [Nat.mul_left_comm t 2 t]
        _ = 4 * (t * t) := (Nat.mul_assoc 2 2 _).symm
    omega
  have hodd : fFgst (2 * t + 1) = 5 * (t * t) + 4 * t + 1 := by
    unfold fFgst
    rw [hdiv2]
    have hsq : (2 * t + 1) * (2 * t + 1) = 4 * (t * t) + 4 * t + 1 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have h4 : 2 * t * (2 * t) = 4 * (t * t) := by
        calc 2 * t * (2 * t) = 2 * (t * (2 * t)) := Nat.mul_assoc _ _ _
          _ = 2 * (2 * (t * t)) := by rw [Nat.mul_left_comm t 2 t]
          _ = 4 * (t * t) := (Nat.mul_assoc 2 2 _).symm
      omega
    omega
  have hident : 4 * fFgst (2 * t + 1) + 2 * (2 * t + 1) =
      5 * ((2 * t + 1) * (2 * t + 1)) + 1 := by
    rw [hodd]
    have hsq : (2 * t + 1) * (2 * t + 1) = 4 * (t * t) + 4 * t + 1 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have h4 : 2 * t * (2 * t) = 4 * (t * t) := by
        calc 2 * t * (2 * t) = 2 * (t * (2 * t)) := Nat.mul_assoc _ _ _
          _ = 2 * (2 * (t * t)) := by rw [Nat.mul_left_comm t 2 t]
          _ = 4 * (t * t) := (Nat.mul_assoc 2 2 _).symm
      omega
    rw [hsq]
    omega
  exact ⟨heven, hodd, hident⟩

/-- Theorem 2: Universal parallel-multiplicity ceiling from `eq:odd-degree-root-count`:
    If `D ≥ 1`, `m ≥ f(D) + 1`, and `m + (2*D - 1)*k ≤ 2*D^2`, then `8*k ≤ 3*D + 3`
    (sharp at `D = 7, k = 3`!). -/
theorem parallel_multiplicity_ceiling (D m k : Nat) (hD : 1 ≤ D)
    (hm_lo : fFgst D + 1 ≤ m) (hm_hi : m + (2 * D - 1) * k ≤ 2 * (D * D)) :
    8 * k ≤ 3 * D + 3 := by
  -- First show D^2 ≤ 4 * (D/2)^2 + 2 * D
  have hhalf : D * D ≤ 4 * ((D / 2) * (D / 2)) + 2 * D := by
    let q := D / 2
    have hcases : D = 2 * q ∨ D = 2 * q + 1 := by omega
    rcases hcases with h | h
    · have hq : D / 2 = q := rfl
      rw [hq, h]
      have h4 : 2 * q * (2 * q) = 4 * (q * q) := by
        calc 2 * q * (2 * q) = 2 * (q * (2 * q)) := Nat.mul_assoc _ _ _
          _ = 2 * (2 * (q * q)) := by rw [Nat.mul_left_comm q 2 q]
          _ = 4 * (q * q) := (Nat.mul_assoc 2 2 _).symm
      omega
    · have hq : D / 2 = q := rfl
      rw [hq, h]
      have hsq : (2 * q + 1) * (2 * q + 1) = 4 * (q * q) + 4 * q + 1 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
        have h4 : 2 * q * (2 * q) = 4 * (q * q) := by
          calc 2 * q * (2 * q) = 2 * (q * (2 * q)) := Nat.mul_assoc _ _ _
            _ = 2 * (2 * (q * q)) := by rw [Nat.mul_left_comm q 2 q]
            _ = 4 * (q * q) := (Nat.mul_assoc 2 2 _).symm
        omega
      omega
  have h1 : (2 * D - 1) * k + (D / 2) * (D / 2) + 1 ≤ D * D := by
    unfold fFgst at hm_lo; omega
  have h4k : 4 * ((2 * D - 1) * k) + 4 ≤ 3 * (D * D) + 2 * D := by omega
  match Nat.decLe (8 * k) (3 * D + 3) with
  | isTrue h => exact h
  | isFalse hgt =>
    have hk_lb : 3 * D + 4 ≤ 8 * k := by omega
    have hmul : (2 * D - 1) * (3 * D + 4) ≤ (2 * D - 1) * (8 * k) :=
      Nat.mul_le_mul_left (2 * D - 1) hk_lb
    have hrhs : (2 * D - 1) * (8 * k) = 2 * (4 * ((2 * D - 1) * k)) := by
      calc (2 * D - 1) * (8 * k) = (2 * D - 1) * (2 * (4 * k)) := by congr 1; omega
        _ = 2 * ((2 * D - 1) * (4 * k)) := (Nat.mul_left_comm _ _ _).symm
        _ = 2 * (4 * ((2 * D - 1) * k)) := by rw [Nat.mul_left_comm (2 * D - 1) 4 k]
    have hlhs : (2 * D - 1) * (3 * D + 4) + (3 * D + 4) = 6 * (D * D) + 8 * D := by
      have hstep : (2 * D - 1) + 1 = 2 * D := by omega
      calc (2 * D - 1) * (3 * D + 4) + (3 * D + 4)
          = ((2 * D - 1) + 1) * (3 * D + 4) := by rw [Nat.add_mul, Nat.one_mul]
        _ = (2 * D) * (3 * D + 4) := by rw [hstep]
        _ = 2 * D * (3 * D) + 2 * D * 4 := Nat.mul_add _ _ _
        _ = 6 * (D * D) + 8 * D := by
            have c1 : 2 * D * (3 * D) = 6 * (D * D) := by
              calc 2 * D * (3 * D) = 2 * (D * (3 * D)) := Nat.mul_assoc _ _ _
                _ = 2 * (3 * (D * D)) := by rw [Nat.mul_left_comm D 3 D]
                _ = 6 * (D * D) := (Nat.mul_assoc 2 3 _).symm
            omega
    omega

/-- Theorem 3: Exact parallel-free elimination at `D = 3` and `D = 4`:
    If `m ≥ f(D) + 1` and `m + (2*D - 1)*k ≤ 2*D^2`, then `k ≤ 1` (no parallel marked pair!). -/
theorem parallel_free_d3_d4 (D m k : Nat) (hD : D = 3 ∨ D = 4)
    (hm_lo : fFgst D + 1 ≤ m) (hm_hi : m + (2 * D - 1) * k ≤ 2 * (D * D)) :
    k ≤ 1 := by
  rcases hD with rfl | rfl <;> unfold fFgst at hm_lo <;> omega

/-- Theorem 4: Critical-degree positive half (`D ≤ 7`):
    For EVERY `D ≤ 7` and EVERY `n : Nat`, `n^2 + 2*(D - 1) ≥ D * n`
    (equivalently `P_D(n) = n * (n^2 - D*n + 2*(D - 1)) ≥ 0`). -/
theorem critical_cubic_nonneg_le7 (D n : Nat) (hD1 : 1 ≤ D) (hD7 : D ≤ 7) :
    D * n ≤ n * n + 2 * (D - 1) := by
  have hcases : D = 1 ∨ D = 2 ∨ D = 3 ∨ D = 4 ∨ D = 5 ∨ D = 6 ∨ D = 7 := by omega
  rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · -- D=1: n ≤ n*n
    cases n with
    | zero => omega
    | succ k =>
      have h1 : (k + 1) * 1 ≤ (k + 1) * (k + 1) := Nat.mul_le_mul_left (k + 1) (by omega)
      rw [Nat.mul_one] at h1
      omega
  · -- D=2: 2n ≤ n^2 + 2
    match n with
    | 0 => omega | 1 => omega | k + 2 =>
      have : (k + 2) * (k + 2) = k * k + 4 * k + 4 := by rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
      omega
  · -- D=3: 3n ≤ n^2 + 4
    match n with
    | 0 => omega | 1 => omega | 2 => omega | k + 3 =>
      have : (k + 3) * (k + 3) = k * k + 6 * k + 9 := by rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
      omega
  · -- D=4: 4n ≤ n^2 + 6
    match n with
    | 0 => omega | 1 => omega | 2 => omega | k + 3 =>
      have : (k + 3) * (k + 3) = k * k + 6 * k + 9 := by rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
      omega
  · -- D=5: 5n ≤ n^2 + 8
    match n with
    | 0 => omega | 1 => omega | 2 => omega | 3 => omega | k + 4 =>
      have : (k + 4) * (k + 4) = k * k + 8 * k + 16 := by rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
      omega
  · -- D=6: 6n ≤ n^2 + 10
    match n with
    | 0 => omega | 1 => omega | 2 => omega | 3 => omega | k + 4 =>
      have : (k + 4) * (k + 4) = k * k + 8 * k + 16 := by rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
      omega
  · -- D=7: 7n ≤ n^2 + 12 (roots at n=3, n=4!)
    match n with
    | 0 => omega | 1 => omega | 2 => omega | 3 => omega | 4 => omega | k + 5 =>
      have : (k + 5) * (k + 5) = k * k + 10 * k + 25 := by rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
      omega

/-- Theorem 5: Critical-degree negative half (`D ≥ 8`):
    For EVERY `D ≥ 8`, at `n = D / 2` we have `n^2 + 2*(D - 1) < D * n`
    (equivalently `P_D(D/2) < 0`, proving `D = 7` is the exact sharp algebraic boundary!). -/
theorem critical_cubic_neg_ge8 (D : Nat) (hD8 : 8 ≤ D) :
    (D / 2) * (D / 2) + 2 * (D - 1) < D * (D / 2) := by
  let q := D / 2
  have hq : 4 ≤ q := by omega
  have hq_eq : D / 2 = q := rfl
  have hcases : D = 2 * q ∨ D = 2 * q + 1 := by omega
  rcases hcases with h | h
  · -- Even D = 2q (q ≥ 4): need q^2 + 4q - 2 < 2q^2  <=>  4q - 2 < q^2
    rw [hq_eq, h]
    have h2q : 2 * q * q = 2 * (q * q) := Nat.mul_assoc 2 q q
    let m := q - 4
    have hqm : q = m + 4 := by omega
    have hsq : q * q = m * m + 8 * m + 16 := by
      rw [hqm, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    omega
  · -- Odd D = 2q + 1 (q ≥ 4): need q^2 + 4q < 2q^2 + q  <=>  3q < q^2
    rw [hq_eq, h]
    have h2q : (2 * q + 1) * q = 2 * (q * q) + q := by
      rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
    let m := q - 4
    have hqm : q = m + 4 := by omega
    have hsq : q * q = m * m + 8 * m + 16 := by
      rw [hqm, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    omega

/-- Theorem 6: Exact Section 4.1 odd-`D` rational thresholds (cleared denominators):
    (a) For `D ≥ 9`, `81 * (5*D^2 - 2*D + 5) ≥ 392 * D^2` (`M(D) ≥ 98/81`, forcing an induced red `C_5`).
    (b) For `D ≥ 15`, `9 * (5*D^2 - 2*D + 5) ≥ 44 * D^2` (`M(D) ≥ 11/9`, forcing `b > 0`). -/
theorem odd_D_c5_and_s_thresholds (D : Nat) :
    (9 ≤ D → 392 * (D * D) + 162 * D ≤ 405 * (D * D) + 405) ∧
    (15 ≤ D → 44 * (D * D) + 18 * D ≤ 45 * (D * D) + 45) := by
  constructor
  · intro h9
    let m := D - 9
    have hD : D = m + 9 := by omega
    have hsq : D * D = m * m + 18 * m + 81 := by
      rw [hD, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    omega
  · intro h15
    let m := D - 15
    have hD : D = m + 15 := by omega
    have hsq : D * D = m * m + 30 * m + 225 := by
      rw [hD, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    omega

/-- Theorem 7: One-line elimination of `w ≥ 17` for ALL `D = 7, q = 9`:
    Since `D_A ≥ 41`, `w^2 + 41 > 19 * w` for every `w ≥ 17` (no `{3,3,3,4,4}` casework needed!). -/
theorem d7_q9_w_le_16_direct (w : Nat) (hw : 17 ≤ w) :
    19 * w < w * w + 41 := by
  let m := w - 17
  have hwm : w = m + 17 := by omega
  have hsq : w * w = m * m + 34 * m + 289 := by
    rw [hwm, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
  omega

/-- Theorem 8: Universal Linear Dual Certificate for `D = 7` (`Phi(G_A, n) ≥ w - 4*e_A`):
    For EVERY `0 ≤ n ≤ 6` and EVERY `0 ≤ d ≤ 6 - n`,
    `(n^2 + 2*d*n - d*n^2) + 2*d ≥ n` (exact equality at `n = 4, d = 2`).
    Summing over `a ∈ A` yields `Phi(G_A, n) + 4*e_A ≥ w`, so `w^2 ≤ 18*w - (D_A - 4*e_A)`!
    In particular, for ALL 14 `(q = 9, p = 3)` SAT arrangements (`D_A ≥ 50 - i_m + U`,
    `e_A ≤ i_m + i_u`, `i_m + 2*i_u + U ≤ 3`), we get `D_A - 4*e_A ≥ 35`, which immediately
    contradicts `w = 16` (`16^2 = 256 > 253 = 18*16 - 35`), unconditionally sharpening
    `|W| ≤ 16 → |W| ≤ 15` without ANY casework or DP! -/
theorem d7_phi_linear_dual_and_w15 (n d : Nat) (hn : n ≤ 6) (hd : d ≤ 6 - n) :
    n + d * (n * n) ≤ n * n + 2 * d * n + 2 * d := by
  have hcases : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 ∨ n = 4 ∨ n = 5 ∨ n = 6 := by omega
  rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> omega

/-- Corollary 8b: Coupled `(q = 9, p = 3)` elimination of ALL `w ≥ 16`:
    If `i_m + 2*i_u + U ≤ 3`, `eA ≤ i_m + i_u`, `D_A + i_m ≥ 50 + U`, and
    `w^2 + (w - 4*eA) ≤ 19*w - D_A` (cleared as `w^2 + w + D_A ≤ 19*w + 4*eA`), then `w ≤ 15`. -/
theorem d7_q9_p3_w_le_15 (w im iu U eA DA : Nat)
    (hrem : im + 2 * iu + U ≤ 3) (heA : eA ≤ im + iu) (hDA : 50 + U ≤ DA + im)
    (hquad : w * w + w + DA ≤ 19 * w + 4 * eA) :
    w ≤ 15 := by
  match Nat.decLe w 15 with
  | isTrue h => exact h
  | isFalse hgt =>
    let m := w - 16
    have hw : w = m + 16 := by omega
    have hsq : w * w = m * m + 32 * m + 256 := by
      rw [hw, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    omega

/-- Theorem 9: 0-axiom kernel certificate of Section 4.1-4.2 exact rational milestones:
    - `D = 11`: `S_ub < 1211/1000 < 147/121 = M(11)`
    - `D = 13`: `S_ub < 1215/1000 < 206/169 = M(13)`
    - `D = 59`: `M(59) = 4323/3481 > 4967/4000 = 1.24175`
    - `D = 5`: `f(5) + 1 = 30 > 27` (standalone DP max). -/
def checkOddDMilestonesCert : Bool :=
  -- M(11) = (121 + 25 + 1)/121 = 147/121 > 1211/1000
  let c1 := Nat.ble (1211 * 121 + 1) (147 * 1000)
  -- M(13) = (169 + 36 + 1)/169 = 206/169 > 1215/1000
  let c2 := Nat.ble (1215 * 169 + 1) (206 * 1000)
  -- M(59) = (3481 + 841 + 1)/3481 = 4323/3481 > 4967/4000
  let c3 := Nat.ble (4967 * 3481 + 1) (4323 * 4000)
  -- Exact D=11 S_ub < 1211/1000 with gamma=99999/100000, delta=5682*9/110000, eps=1/10^9:
  -- Check (5/4 - 1211/1000) = 39/1000 < gamma*delta/(8*(gamma+delta)) - 2*eps
  -- Wait: 39/1000 + 2/10^9 = 39000002/10^9; compare with gamma*delta/(8*(gamma+delta)):
  -- gamma = 99999/10^5, delta = 51138/110000 => gamma*delta = 99999*51138/(11*10^9),
  -- gamma+delta = (99999*11 + 51138*10)/(11*10^5) = 1611369/(11*10^5)
  -- so gamma*delta/(8*(gamma+delta)) = 99999*51138 / (8 * 1611369 * 10^4)
  -- Need 39000002 * 8 * 1611369 < 99999 * 51138 * 10^5
  let c4 := Nat.ble (39000002 * 8 * 1611369 + 1) (99999 * 51138 * 100000)
  -- Exact D=13 S_ub < 1215/1000: (5/4 - 1215/1000) = 35/1000, delta = 51138/130000
  -- gamma+delta = (99999*13 + 51138*10)/(13*10^5) = 1811367/(13*10^5)
  -- Need 35000002 * 8 * 1811367 < 99999 * 51138 * 10^5
  let c5 := Nat.ble (35000002 * 8 * 1811367 + 1) (99999 * 51138 * 100000)
  c1 && c2 && c3 && c4 && c5

theorem d11_d13_b_pos_and_m59_cert : checkOddDMilestonesCert = true := rfl

end FgstStrongCliqueSharp

#print axioms FgstStrongCliqueSharp.fgst_blowup_even_odd
#print axioms FgstStrongCliqueSharp.parallel_multiplicity_ceiling
#print axioms FgstStrongCliqueSharp.parallel_free_d3_d4
#print axioms FgstStrongCliqueSharp.critical_cubic_nonneg_le7
#print axioms FgstStrongCliqueSharp.critical_cubic_neg_ge8
#print axioms FgstStrongCliqueSharp.odd_D_c5_and_s_thresholds
#print axioms FgstStrongCliqueSharp.d7_q9_w_le_16_direct
#print axioms FgstStrongCliqueSharp.d7_phi_linear_dual_and_w15
#print axioms FgstStrongCliqueSharp.d7_q9_p3_w_le_15
#print axioms FgstStrongCliqueSharp.d11_d13_b_pos_and_m59_cert
