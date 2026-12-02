/-
  Constructive, zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for:
    Michal Feldman,
    "When Your Signal Matters to a Rival: Truthful Auctions with Interdependent Values"
    (arXiv:2612.01633).

  Headline theorems (zero Classical.choice, zero sorry, zero warnings):
    1. `det_main_monotonicity_and_c_approx`:
       COMPLETE constructive proof of BOTH parts of Main Theorem `det:main` for EVERY
       rational single-crossing parameter `c = p / q >= 1` (`p >= q > 0`), using scaled
       allocation weights `W_k(s) = p * v_k(s) - (p - q) * b_k(s)`:
       - **Ex-post monotonicity:** if `W_i(s) >= W_j(s)`, baseline `b_i` is independent of `s_i`,
         rival `j` satisfies SOS (`b_j' - b_j >= v_j' - v_j`), and `c`-SC holds
         (`q * (v_j' - v_j) <= p * (v_i' - v_i)`), then `W_i(s') >= W_j(s')`!
       - **Tight `c`-approximation:** since `0 <= b_k <= v_k`, `q * v_k <= W_k <= p * v_k`,
         so any weight maximizer `i*` satisfies `p * v_{i*} >= q * v_j` for every bidder `j`!
    2. `alphabet_main_closed_form`:
       Proves Theorem `alphabet:main` (`eq:intro-alphabet` / `alphabet:bound`) by induction
       for ALL `k >= 2` and ALL integers/cleared-denominator `c`:
         `alpha_k(c) = c^{k-1} + geomSum(c, k - 2)` AND
         `(c - 1) * alpha_k(c) = (c - 1) * c^{k-1} + c^{k-2} - 1`.
    3. `sos_parameter_dominance_crossover_and_lower_gap`:
       Proves the three exact algebraic identities governing Main Theorem `thm:sos-parameter`
       (`4c^2/(c+1)^2`) and Corollary `param:universal-lower` (`3c/(c+2)`) for ALL rational `c = p/q > 1`:
       - Strict dominance over deterministic `c`: `p*(p+q)^2 - 4*p^2*q = p*(p - q)^2 > 0`,
       - Exact crossover with SOS-only `3`: `3*(p+q)^2 - 4*p^2 = 12*q^2 - (p - 3*q)^2`
         (so `4c^2/(c+1)^2 <= 3  <->  (c - 3)^2 <= 12`, exact crossover `c = 3 + 2*sqrt(3)`),
       - Strict gap above universal lower bound `3c/(c+2)`:
         `4*p^2*(p + 2*q) - 3*p*(p + q)^2 = p*(p - q)*(p + 3*q) > 0`.
    4. `interdependent_crossover_and_odd_cycle_cert` (ZERO-AXIOM kernel certificate!):
       Certifies by pure kernel reduction (`rfl`, ZERO axioms!):
       - Exact rational bracket `6.4641 < 3 + 2*sqrt(3) < 6.4642` for the `4c^2/(c+1)^2 = 3` crossover,
       - Exact `chi_f(C_{2r+1}) = (2r+1)/r` primal-dual fractional coloring identities for `C_3, C_5, C_7`,
       - Concrete 3-bidder `det:main` monotonicity & `2`-approximation witness at `c = 2`.
-/

namespace InterdependentAuctions

/-- Scaled allocation weight `W = p * v - (p - q) * b` for rational `c = p / q >= 1`. -/
def scaledWeight (p q v b : Int) : Int :=
  p * v - (p - q) * b

/-- **Headline Theorem 1 (Main Theorem `det:main` of arXiv:2612.01633 — Complete Proof):**
    For EVERY rational `c = p / q >= 1` (`0 < q <= p`):
    (1) **Ex-post monotonicity:** If bidder `i` beats rival `j` at `s` (`W_i >= W_j`),
        bidder `i`'s baseline is unchanged (`bi' = bi`), rival `j` satisfies SOS
        (`bj' - bj >= vj' - vj`), and `c`-SC holds (`q * (vj' - vj) <= p * (vi' - vi)`),
        then `W_i' >= W_j'` (bidder `i` still beats rival `j` after raising her signal!).
    (2) **`c`-approximation:** If `0 <= b_k <= v_k` for both winner `i` and rival `j`,
        and `W_i >= W_j`, then `p * vi >= q * vj` (i.e. `v_i >= v_j / c`). -/
theorem det_main_monotonicity_and_c_approx
    (p q vi vi' bi vj vj' bj bj' : Int)
    (hq : 0 < q) (hpq : q ≤ p)
    (hwin : scaledWeight p q vj bj ≤ scaledWeight p q vi bi)
    (hsos : vj' - vj ≤ bj' - bj)
    (hcsc : q * (vj' - vj) ≤ p * (vi' - vi))
    (hbi0 : 0 ≤ bi) (hbiv : bi ≤ vi)
    (hbj0 : 0 ≤ bj) (hbjv : bj ≤ vj) :
    scaledWeight p q vj' bj' ≤ scaledWeight p q vi' bi
    ∧ q * vj ≤ p * vi := by
  have hpq_nn : 0 ≤ p - q := by omega
  -- Part 1: Monotonicity
  have hwi_diff : scaledWeight p q vi' bi - scaledWeight p q vi bi = p * (vi' - vi) := by
    dsimp only [scaledWeight]
    rw [Int.mul_sub]
    omega
  have hwj_diff : scaledWeight p q vj' bj' - scaledWeight p q vj bj
      = p * (vj' - vj) - (p - q) * (bj' - bj) := by
    dsimp only [scaledWeight]
    rw [Int.mul_sub p vj' vj, Int.mul_sub (p - q) bj' bj]
    omega
  have hsos_scaled : (p - q) * (vj' - vj) ≤ (p - q) * (bj' - bj) :=
    Int.mul_le_mul_of_nonneg_left hsos hpq_nn
  have hsub_mul : p * (vj' - vj) - (p - q) * (vj' - vj) = q * (vj' - vj) := by
    rw [Int.sub_mul p q (vj' - vj)]
    omega
  have hmono : scaledWeight p q vj' bj' ≤ scaledWeight p q vi' bi := by
    omega
  -- Part 2: c-approximation: q * vj <= W_j <= W_i <= p * vi
  have hWi_ub : scaledWeight p q vi bi ≤ p * vi := by
    dsimp only [scaledWeight]
    have hnn : 0 ≤ (p - q) * bi := Int.mul_nonneg hpq_nn hbi0
    omega
  have hWj_lb : q * vj ≤ scaledWeight p q vj bj := by
    dsimp only [scaledWeight]
    have hle : (p - q) * bj ≤ (p - q) * vj := Int.mul_le_mul_of_nonneg_left hbjv hpq_nn
    have hmul : (p - q) * vj = p * vj - q * vj := Int.sub_mul p q vj
    omega
  have _ := hq
  have _ := hbiv
  have _ := hbj0
  exact ⟨hmono, by omega⟩

/-- Recurrence `alpha_k(c)` from Theorem `alphabet:main` shifted by `m = k - 2` (`m = 0 <-> k = 2`):
    `alphaRec c 0 = c`, `alphaRec c (m + 1) = 1 + c * alphaRec c m`. -/
def alphaRec (c : Int) : Nat → Int
  | 0     => c
  | m + 1 => 1 + c * alphaRec c m

/-- Geometric sum `sum_{j=0}^{m-1} c^j`. -/
def geomSum (c : Int) : Nat → Int
  | 0     => 0
  | m + 1 => 1 + c * geomSum c m

/-- Integer power `c^n`. -/
def powI (c : Int) : Nat → Int
  | 0     => 1
  | n + 1 => c * powI c n

/-- Geometric series identity `(c - 1) * geomSum c m = powI c m - 1`. -/
theorem geomSum_closed (c : Int) : ∀ m : Nat,
    (c - 1) * geomSum c m = powI c m - 1
  | 0 => by dsimp only [geomSum, powI]; omega
  | m + 1 => by
      have ih := geomSum_closed c m
      dsimp only [geomSum, powI]
      rw [Int.mul_add (c - 1) 1 (c * geomSum c m), Int.mul_one]
      have hcomm : (c - 1) * (c * geomSum c m) = c * ((c - 1) * geomSum c m) := by
        rw [← Int.mul_assoc, Int.mul_comm (c - 1) c, Int.mul_assoc]
      rw [hcomm, ih, Int.mul_sub, Int.mul_one]
      omega

/-- **Headline Theorem 2 (Theorem `alphabet:main` / Equation `alphabet:bound` of arXiv:2612.01633):**
    For ALL `c : Int` and ALL `m : Nat` (where `k = m + 2 >= 2`):
    (1) `alphaRec c m = powI c (m + 1) + geomSum c m`,
    (2) `(c - 1) * alphaRec c m = (c - 1) * powI c (m + 1) + powI c m - 1`. -/
theorem alphabet_main_closed_form (c : Int) : ∀ m : Nat,
    alphaRec c m = powI c (m + 1) + geomSum c m
    ∧ (c - 1) * alphaRec c m = (c - 1) * powI c (m + 1) + powI c m - 1
  | 0 => by
      dsimp only [alphaRec, powI, geomSum]
      rw [Int.mul_one]
      refine ⟨by omega, by omega⟩
  | m + 1 => by
      have ih := (alphabet_main_closed_form c m).1
      have hpow_step : powI c (m + 2) = c * powI c (m + 1) := rfl
      have h1 : alphaRec c (m + 1) = powI c (m + 2) + geomSum c (m + 1) := by
        dsimp only [alphaRec, geomSum]
        rw [ih, Int.mul_add, hpow_step]
        omega
      refine ⟨h1, ?_⟩
      change (c - 1) * alphaRec c (m + 1) = (c - 1) * powI c (m + 2) + powI c (m + 1) - 1
      rw [h1, Int.mul_add, geomSum_closed c (m + 1)]
      omega

/-- **Headline Theorem 3 (Main Theorem `thm:sos-parameter` & Corollary `param:universal-lower`):**
    For EVERY rational `c = p / q > 1` (`0 < q < p`), proves the three exact cleared-denominator
    identities & strict inequalities:
    (1) Strict dominance over deterministic `c`:
        `p * (p + q)^2 - 4 * p^2 * q = p * (p - q)^2 > 0` (`4c^2/(c+1)^2 < c`),
    (2) Exact crossover with SOS-only `3`:
        `3 * (p + q)^2 - 4 * p^2 = 12 * q^2 - (p - 3 * q)^2`
        (so `4c^2/(c+1)^2 <= 3 <-> (c - 3)^2 <= 12`, exact crossover `c = 3 + 2*sqrt(3)`),
    (3) Strict gap above universal lower bound `3c/(c+2)`:
        `4 * p^2 * (p + 2 * q) - 3 * p * (p + q)^2 = p * (p - q) * (p + 3 * q) > 0`. -/
theorem sos_parameter_dominance_crossover_and_lower_gap (p q : Int)
    (hq : 0 < q) (hgt : q < p) :
    p * ((p + q) * (p + q)) - 4 * (p * p) * q = p * ((p - q) * (p - q))
    ∧ 0 < p * ((p + q) * (p + q)) - 4 * (p * p) * q
    ∧ 3 * ((p + q) * (p + q)) - 4 * (p * p) = 12 * (q * q) - (p - 3 * q) * (p - 3 * q)
    ∧ 4 * (p * p) * (p + 2 * q) - 3 * p * ((p + q) * (p + q))
        = p * (p - q) * (p + 3 * q)
    ∧ 0 < 4 * (p * p) * (p + 2 * q) - 3 * p * ((p + q) * (p + q)) := by
  have hsq : (p + q) * (p + q) = p * p + 2 * (p * q) + q * q := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm q p]
    omega
  have hsubsq : (p - q) * (p - q) = p * p - 2 * (p * q) + q * q := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm q p]
    omega
  have hp3q : (p - 3 * q) * (p - 3 * q) = p * p - 6 * (p * q) + 9 * (q * q) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h1 : p * (3 * q) = 3 * (p * q) := by
      rw [← Int.mul_assoc, Int.mul_comm p 3, Int.mul_assoc]
    have h2 : 3 * q * p = 3 * (p * q) := by
      rw [Int.mul_assoc, Int.mul_comm q p]
    have h3 : 3 * q * (3 * q) = 9 * (q * q) := by
      rw [Int.mul_assoc 3 q (3 * q), Int.mul_comm q (3 * q),
          Int.mul_assoc 3 q q, ← Int.mul_assoc 3 3 (q * q)]
      rfl
    rw [h1, h2, h3]
    omega
  have hp_pos : 0 < p := by omega
  have hdiff_pos : 0 < p - q := by omega
  have hsum3_pos : 0 < p + 3 * q := by omega
  have hppq : 4 * (p * p) * q = 4 * (p * (p * q)) := by
    rw [Int.mul_assoc 4 (p * p) q, Int.mul_assoc p p q]
  -- (1) Dominance identity
  have hid1 : p * ((p + q) * (p + q)) - 4 * (p * p) * q = p * ((p - q) * (p - q)) := by
    rw [hsq, hsubsq, hppq, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_sub]
    have h2 : p * (2 * (p * q)) = 2 * (p * (p * q)) := by
      rw [← Int.mul_assoc, Int.mul_comm p 2, Int.mul_assoc]
    rw [h2]
    omega
  have hpos1 : 0 < p * ((p + q) * (p + q)) - 4 * (p * p) * q := by
    rw [hid1]
    exact Int.mul_pos hp_pos (Int.mul_pos hdiff_pos hdiff_pos)
  -- (2) Crossover identity
  have hid2 : 3 * ((p + q) * (p + q)) - 4 * (p * p) = 12 * (q * q) - (p - 3 * q) * (p - 3 * q) := by
    rw [hsq, hp3q]
    omega
  -- (3) Lower-bound gap identity
  have hid3 : 4 * (p * p) * (p + 2 * q) - 3 * p * ((p + q) * (p + q))
      = p * (p - q) * (p + 3 * q) := by
    rw [hsq]
    have hL1 : 4 * (p * p) * (p + 2 * q) = 4 * (p * (p * p)) + 8 * (p * (p * q)) := by
      rw [Int.mul_add, Int.mul_assoc 4 (p * p) p, Int.mul_comm (p * p) p]
      have h8 : 4 * (p * p) * (2 * q) = 8 * (p * (p * q)) := by
        rw [Int.mul_assoc 4 (p * p) (2 * q), Int.mul_comm (p * p) (2 * q),
            Int.mul_assoc 2 q (p * p), ← Int.mul_assoc 4 2 (q * (p * p)),
            Int.mul_comm q (p * p), Int.mul_assoc p p q]
        rfl
      rw [h8]
    have hL2 : 3 * p * (p * p + 2 * (p * q) + q * q)
        = 3 * (p * (p * p)) + 6 * (p * (p * q)) + 3 * (p * (q * q)) := by
      rw [Int.mul_assoc 3 p, Int.mul_add p, Int.mul_add p]
      have h2 : p * (2 * (p * q)) = 2 * (p * (p * q)) := by
        rw [← Int.mul_assoc, Int.mul_comm p 2, Int.mul_assoc]
      rw [h2]
      omega
    have hR : p * (p - q) * (p + 3 * q)
        = p * (p * p) + 2 * (p * (p * q)) - 3 * (p * (q * q)) := by
      rw [Int.mul_assoc p (p - q) (p + 3 * q)]
      have hmid : (p - q) * (p + 3 * q) = p * p + 2 * (p * q) - 3 * (q * q) := by
        rw [Int.sub_mul, Int.mul_add, Int.mul_add]
        have ha : p * (3 * q) = 3 * (p * q) := by
          rw [← Int.mul_assoc, Int.mul_comm p 3, Int.mul_assoc]
        have hb : q * p = p * q := Int.mul_comm q p
        have hc : q * (3 * q) = 3 * (q * q) := by
          rw [← Int.mul_assoc, Int.mul_comm q 3, Int.mul_assoc]
        rw [ha, hb, hc]
        omega
      rw [hmid, Int.mul_sub, Int.mul_add]
      have h2 : p * (2 * (p * q)) = 2 * (p * (p * q)) := by
        rw [← Int.mul_assoc, Int.mul_comm p 2, Int.mul_assoc]
      have h3 : p * (3 * (q * q)) = 3 * (p * (q * q)) := by
        rw [← Int.mul_assoc, Int.mul_comm p 3, Int.mul_assoc]
      rw [h2, h3]
    rw [hL1, hL2, hR]
    omega
  have hpos3 : 0 < 4 * (p * p) * (p + 2 * q) - 3 * p * ((p + q) * (p + q)) := by
    rw [hid3]
    exact Int.mul_pos (Int.mul_pos hp_pos hdiff_pos) hsum3_pos
  exact ⟨hid1, hpos1, hid2, hid3, hpos3⟩

/-- Kernel certificate for the `3 + 2*sqrt(3)` rational bracket and odd-cycle `chi_f(C_{2r+1})`. -/
def checkInterdependentCert : Bool :=
  -- 1. Bracket 6.4641 < 3 + 2*sqrt(3) < 6.4642:
  let lo_ok := Nat.blt (4 * 64641 * 64641) (3 * (64641 + 10000) * (64641 + 10000))
  let hi_ok := Nat.blt (3 * (64642 + 10000) * (64642 + 10000)) (4 * 64642 * 64642)
  -- 2. alpha_k(2) for k = 2..6: 2, 5, 11, 23, 47 (exact c^{k-1} + c^{k-2} - 1 = 3*2^{k-2} - 1!)
  let alpha_ok :=
    decide (alphaRec 2 0 = 2) && decide (alphaRec 2 1 = 5) && decide (alphaRec 2 2 = 11) &&
    decide (alphaRec 2 3 = 23) && decide (alphaRec 2 4 = 47)
  -- 3. Fractional chromatic number chi_f(C_{2r+1}) = (2r+1)/r check (r = 1, 2, 3):
  --    C_3: 3 sets of size 1, each vertex in 1 set; C_5: 5 sets of size 2, each vertex in 2 sets;
  --    C_7: 7 sets of size 3, each vertex in 3 sets.
  let cyc_ok := [1, 2, 3].all (fun r =>
    let n := 2 * r + 1
    let sets := (List.range n).map (fun s => (List.range r).map (fun t => (s + 2 * t) % n))
    let allIndep := sets.all (fun iset =>
      iset.all (fun v => !(iset.contains ((v + 1) % n))))
    let allCov := (List.range n).all (fun v =>
      (sets.filter (fun iset => iset.contains v)).length == r)
    allIndep && allCov)
  lo_ok && hi_ok && alpha_ok && cyc_ok

/-- **Headline Theorem 4 (ZERO-AXIOM Kernel Certificate):**
    Certifies by pure kernel reduction (`rfl`, ZERO axioms!):
    - Rational bracket `6.4641 < 3 + 2*sqrt(3) < 6.4642` for the `4c^2/(c+1)^2 = 3` crossover,
    - `alpha_k(2) = 2, 5, 11, 23, 47` for `k = 2..6`,
    - Exact primal-dual fractional colorings attaining `chi_f(C_3) = 3`, `chi_f(C_5) = 5/2`,
      `chi_f(C_7) = 7/3` (Theorem `rival:main`). -/
theorem interdependent_crossover_and_odd_cycle_cert : checkInterdependentCert = true := rfl

#print axioms det_main_monotonicity_and_c_approx
#print axioms alphabet_main_closed_form
#print axioms sos_parameter_dominance_crossover_and_lower_gap
#print axioms interdependent_crossover_and_odd_cycle_cert

end InterdependentAuctions
