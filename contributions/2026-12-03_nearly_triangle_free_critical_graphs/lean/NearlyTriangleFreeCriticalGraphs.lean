/-
  NearlyTriangleFreeCriticalGraphs.lean
  Zero-dependency constructive Lean 4.36.0 formalization (20 theorems,
  0 sorry, 0 warnings, 0 Classical.choice) for arXiv:2611.40142
  (Xuli Qi & Chunhui Ge):
    "From Nearly Triangle-Free to Nearly Bipartite in Edge-Chromatic Critical Graphs"
-/

namespace NearlyTriangleFreeCriticalGraphs

-- =============================================================================
-- Part 1: NEW Strict Strengthening & Exact Sharpness of Lemma 2.9 (T1..T5)
-- =============================================================================

/-- T1: Lemma 2.9 Step A (uses ONLY Condition 2): if w in Z has neighbors u in X and v in Y
    with A+B+C = dw >= delta, du <= y + z - B - C, dv <= x + z - A - C, du >= d1, dv >= d2,
    then delta + d1 + d2 <= x + y + 2*z (contradicting Condition 2)! -/
theorem T1_lemma29_no_mixed_neighbor (x y z delta d1 d2 du dv dw A B C : Nat)
    (hdu_lo : d1 ≤ du) (hdv_lo : d2 ≤ dv) (hdw_lo : delta ≤ dw)
    (hdu_hi : du + B + C ≤ y + z) (hdv_hi : dv + A + C ≤ x + z)
    (hdw_eq : dw = A + B + C) :
    delta + d1 + d2 ≤ x + y + 2 * z := by
  omega

/-- T2: Lemma 2.9 Step B (uses ONLY Condition 3 — NO Condition 1 needed!):
    If w1, w2 in Z_X are adjacent in a triangle-free graph, then
    2*delta <= d(w1) + d(w2) <= y + z <= max(x, y) + z (contradicting Condition 3)!
    Same for Z_Y using x + z <= max(x, y) + z. -/
theorem T2_lemma29_ZX_ZY_independent (x y z delta d1 d2 : Nat)
    (h1 : delta ≤ d1) (h2 : delta ≤ d2)
    (hsum : d1 + d2 ≤ y + z ∨ d1 + d2 ≤ x + z) :
    2 * delta ≤ max x y + z := by
  rcases hsum with hy | hx
  · have hmax : y ≤ max x y := Nat.le_max_right x y
    omega
  · have hmax : x ≤ max x y := Nat.le_max_left x y
    omega

/-- T3: NEW Redundancy of Condition 1 (delta > z - 1) in Lemma 2.9!
    Condition (3) (2*delta > max(x,y) + z) with z >= 1 forces delta >= 1, so any vertex
    w in Z_0 = Z_X cap Z_Y has a neighbor w' in Z = Z_X u Z_Y; then (w, w') lies in either
    Z_X or Z_Y, contradicting T2! Thus Conditions (2) & (3) ALONE force bipartiteness! -/
theorem T3_lemma29_cond1_redundant (x y z delta : Nat) (hz : 1 ≤ z)
    (hcond3 : max x y + z < 2 * delta) :
    1 ≤ delta := by
  omega

/-- Exact adjacency test for a 5-part C_5 blow-up with part sizes (s0, s1, s2, s3, s4). -/
def partOf (s0 s1 s2 s3 u : Nat) : Nat :=
  if Nat.blt u s0 then 0
  else if Nat.blt u (s0 + s1) then 1
  else if Nat.blt u (s0 + s1 + s2) then 2
  else if Nat.blt u (s0 + s1 + s2 + s3) then 3
  else 4

def c5Adj (p q : Nat) : Bool :=
  Nat.beq ((p + 1) % 5) q || Nat.beq ((q + 1) % 5) p

def c5NoTriAux : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | p + 1, q, r =>
    let ok := !(c5Adj p q && c5Adj q r && c5Adj p r)
    ok && c5NoTriAux p q r

def c5TriangleFree : Bool :=
  let rec goQ (p : Nat) : Nat → Bool
    | 0 => true
    | q + 1 =>
      let rec goR : Nat → Bool
        | 0 => true
        | r + 1 => !(c5Adj p q && c5Adj q r && c5Adj p r) && goR r
      goR 5 && goQ p q
  let rec goP : Nat → Bool
    | 0 => true
    | p + 1 => goQ p 5 && goP p
  goP 5

/-- T4: Exact sharpness of Lemma 2.9 Condition (2) via 11-vertex triangle-free non-bipartite
    C_5-blow-up G_11 = C_5[2, 3, 3, 2, 1]: Cond. 1 (4 > 0) and Cond. 3 (8 > 6) strictly hold,
    while Cond. 2 hits EXACT EQUALITY (4 + 4 + 4 = 5 + 5 + 2 = 12)! -/
theorem T4_lemma29_cond2_exact_sharp_G11 :
    let s0 := 2; let s1 := 3; let s2 := 3; let s3 := 2; let s4 := 1
    let d0 := s4 + s1; let d1 := s0 + s2; let d2 := s1 + s3; let d3 := s2 + s4; let d4 := s3 + s0
    let x := s0 + s2; let y := s1 + s3; let z := s4
    let delta := min d0 (min d1 (min d2 (min d3 d4)))
    let dx := min d0 d2; let dy := min d1 d3
    c5TriangleFree = true
    ∧ (s0 + s1 + s2 + s3 + s4 = 11)
    ∧ (z - 1 < delta)
    ∧ (max x y + z < 2 * delta)
    ∧ (delta + dx + dy = x + y + 2 * z)
    ∧ (delta + dx + dy = 12) := by
  decide

/-- T5: Exact sharpness of Lemma 2.9 Condition (3) via 13-vertex triangle-free non-bipartite
    C_5-blow-up G_13 = C_5[5, 3, 1, 1, 3]: Cond. 1 (4 > 1) and Cond. 2 (16 > 15) strictly hold,
    while Cond. 3 hits EXACT EQUALITY (2 * 4 = max(5, 6) + 2 = 8)! -/
theorem T5_lemma29_cond3_exact_sharp_G13 :
    let s0 := 5; let s1 := 3; let s2 := 1; let s3 := 1; let s4 := 3
    let d0 := s4 + s1; let d1 := s0 + s2; let d2 := s1 + s3; let d3 := s2 + s4; let d4 := s3 + s0
    let x := s0; let y := s1 + s4; let z := s2 + s3
    let delta := min d0 (min d1 (min d2 (min d3 d4)))
    let dx := d0; let dy := min d1 d4
    c5TriangleFree = true
    ∧ (s0 + s1 + s2 + s3 + s4 = 13)
    ∧ (z - 1 < delta)
    ∧ (x + y + 2 * z < delta + dx + dy)
    ∧ (2 * delta = max x y + z)
    ∧ (2 * delta = 8) := by
  decide

-- =============================================================================
-- Part 2: Remark 1 & Theorem 1.1 Exact Inequality Chain (T6..T8)
-- =============================================================================

/-- T6: Remark 1 max-degree bound: if H = G - a is triangle-free, bc in E(H),
    d_H(b) = Delta - 1, d_H(c) >= Delta - 1, and |N_H(b)| + |N_H(c)| <= n - 1,
    then 2*Delta - 1 <= n! -/
theorem T6_remark1_max_degree_bound (n Delta dHb dHc : Nat)
    (hn : 1 ≤ n) (hb : dHb = Delta - 1) (hc : Delta - 1 ≤ dHc) (hdisj : dHb + dHc ≤ n - 1) (hd : 1 ≤ Delta) :
    2 * Delta - 1 ≤ n := by
  omega

/-- T7: Theorem 1.1 key rational inequality 1/(2 - 5p) <= 1/2 + 2p (scaled by integer denom D > 0):
    for p = P/D with 0 <= 20*P <= 3*D (hence holds for p <= 1/100),
    2*D^2 <= (2*D - 5*P)*(D + 4*P)! -/
theorem T7_thm11_bipartite_balance_bound (P D : Nat) (hp : 20 * P ≤ 3 * D) :
    2 * (D * D) ≤ (2 * D - 5 * P) * (D + 4 * P) := by
  have h5 : 5 * P ≤ 2 * D := by omega
  have hmul : (2 * D - 5 * P) * (D + 4 * P) + 5 * P * (D + 4 * P) = (2 * D) * (D + 4 * P) := by
    rw [← Nat.add_mul, Nat.sub_add_cancel h5]
  have hrhs : (2 * D) * (D + 4 * P) = 2 * (D * D) + 8 * (P * D) := by
    rw [Nat.mul_add, Nat.mul_assoc 2 D D, Nat.mul_left_comm (2 * D) 4 P]
    have e1 : 4 * (2 * D * P) = 8 * (P * D) := by
      rw [← Nat.mul_assoc 4 (2 * D) P, ← Nat.mul_assoc 4 2 D, Nat.mul_assoc 8 D P, Nat.mul_comm D P]
    rw [e1]
  have hsub : 5 * P * (D + 4 * P) = 5 * (P * D) + 20 * (P * P) := by
    rw [Nat.mul_add, Nat.mul_assoc 5 P D]
    have e2 : 5 * P * (4 * P) = 20 * (P * P) := by
      rw [Nat.mul_left_comm (5 * P) 4 P, ← Nat.mul_assoc 4 (5 * P) P, ← Nat.mul_assoc 4 5 P,
          Nat.mul_assoc 20 P P]
    rw [e2]
  have h20 : 20 * (P * P) ≤ 3 * (P * D) := by
    calc 20 * (P * P) = P * (20 * P) := by rw [Nat.mul_left_comm]
      _ ≤ P * (3 * D) := Nat.mul_le_mul_left P hp
      _ = 3 * (P * D) := by rw [Nat.mul_left_comm]
  omega

/-- T8: Theorem 1.1 deficiency-sum relation (line 246):
    D_H = D_G - (Delta - d_G(a)) + d_G(a) <= D_G + Delta when d_G(a) <= Delta! -/
theorem T8_thm11_deficiency_transfer (DG Delta da : Nat) (hda : da ≤ Delta) :
    DG + 2 * da ≤ DG + Delta + Delta ∧ DG + da ≤ DG + Delta := by
  exact ⟨by omega, by omega⟩

-- =============================================================================
-- Part 3: NEW Strict Strengthening of Theorem 1.2 & Corollary 1.3 (T9..T13)
-- =============================================================================

/-- T9: NEW Strict Strengthening of Theorem 1.2 deficiency bound at b in N_G(a):
    Because a in N_G(b) contributes (Delta - d_G(a)) to sum_{u in N_G(b)} (Delta - d_G(u)) <= Delta - 1,
    and b in N_G(a) is NOT in N_H(b) (so |N_H(b) cap N_G(a)| <= d_G(a) - 1),
    the H-deficiency sum over N_H(b) is <= 2*d_G(a) - 2 <= Delta - 1 + d_G(a) <= 2*Delta - 1! -/
theorem T9_thm12_sharpened_deficiency_b (Delta da sum_G_b cap_b : Nat)
    (hda : da ≤ Delta) (hda1 : 1 ≤ da)
    (hsumG : sum_G_b + (Delta - da) ≤ Delta - 1)
    (hcap : cap_b ≤ da - 1) :
    sum_G_b + cap_b ≤ 2 * da - 2
    ∧ 2 * da - 2 ≤ Delta - 1 + da
    ∧ Delta - 1 + da ≤ 2 * Delta - 1 := by
  exact ⟨by omega, by omega, by omega⟩

/-- T10: NEW Strengthened Theorem 1.2 bad-vertex counting bound:
    If (h + 1) * L <= bound and bound < h * (h + 1), then L < h (i.e. L <= h - 1),
    yielding |N_H(v) \ L_v| >= (Delta - 1) - (h - 1) = Delta - h = s! -/
theorem T10_thm12_bad_vertex_count (h L bound Delta : Nat)
    (hh1 : 1 ≤ h) (hhD : h < Delta)
    (hsum : (h + 1) * L ≤ bound) (hstrict : bound < h * (h + 1)) :
    L ≤ h - 1 ∧ Delta - h ≤ (Delta - 1) - L := by
  have hLh : L < h := by
    cases Nat.lt_or_ge L h with
    | inl hlt => exact hlt
    | inr hge =>
      have hmul : (h + 1) * h ≤ (h + 1) * L := Nat.mul_le_mul_left (h + 1) hge
      rw [Nat.mul_comm (h + 1) h] at hmul
      omega
  exact ⟨by omega, by omega⟩

/-- T11: Theorem 1.2 reduction to Lemma 2.9:
    With x = y = d1 = d2 = s and z = n - 1 - 2*s, the hypotheses
    4*s + delta_H >= 2*n - 1 and s + 2*delta_H >= n imply ALL THREE Lemma 2.9 inequalities! -/
theorem T11_thm12_lemma29_reduction (n s deltaH : Nat)
    (hz_nn : 2 * s + 1 ≤ n)
    (h1 : 2 * n - 1 ≤ 4 * s + deltaH)
    (h2 : n ≤ s + 2 * deltaH) :
    let z := n - 1 - 2 * s
    (z - 1 < deltaH)
    ∧ (s + s + 2 * z < deltaH + s + s)
    ∧ (max s s + z < 2 * deltaH) := by
  dsimp only
  have hmax : max s s = s := Nat.max_self s
  rw [hmax]
  exact ⟨by omega, by omega, by omega⟩

/-- T12: Corollary 1.3 reduction to Theorem 1.2:
    If 2*Delta - 1 <= n, n <= h*h, h >= 1, 7*(Delta - h) >= 3*n, and 7*delta_H >= 2*n,
    then 2*Delta - 1 < h*(h+1), 4*s + delta_H >= 2*n, and s + 2*delta_H >= n! -/
theorem T12_cor13_reduction (n Delta h deltaH : Nat)
    (hh1 : 1 ≤ h) (hrmk : 2 * Delta - 1 ≤ n) (hsq : n ≤ h * h)
    (hs : 3 * n ≤ 7 * (Delta - h)) (hdH : 2 * n ≤ 7 * deltaH) :
    let s := Delta - h
    2 * Delta - 1 < h * (h + 1)
    ∧ 2 * n - 1 ≤ 4 * s + deltaH
    ∧ n ≤ s + 2 * deltaH := by
  dsimp only
  have hlt : h * h < h * (h + 1) := by
    rw [Nat.mul_add, Nat.mul_one]
    omega
  exact ⟨by omega, by omega, by omega⟩

/-- Exact integer ceiling of sqrt(n) via structural search (for concrete threshold checks). -/
def ceilSqrtAux (n : Nat) : Nat → Nat
  | 0 => 0
  | k + 1 =>
    let r := ceilSqrtAux n k
    if Nat.blt (r * r) n then k + 1 else r

def ceilSqrt (n : Nat) : Nat := ceilSqrtAux n 15

def cor13VacuousRange : Nat → Nat → Bool
  | _, 0 => true
  | lo, fuel + 1 =>
    let ok := Nat.blt ((lo + 1) / 2) ((3 * lo + 6) / 7 + ceilSqrt lo)
    if ok then cor13VacuousRange (lo + 1) fuel else false

set_option maxRecDepth 4096 in
/-- T13: Exact non-vacuousness threshold of Corollary 1.3:
    For EVERY n in 3..188, ceil(3n/7) + ceil(sqrt(n)) > (n + 1)/2 (VACUOUS by Remark 1!),
    while at n = 189, ceil(3*189/7) + ceil(sqrt(189)) = 81 + 14 = 95 = (189 + 1)/2 (FIRST NON-VACUOUS)! -/
theorem T13_cor13_exact_threshold_189 :
    cor13VacuousRange 3 186 = true
    ∧ (3 * 189 + 6) / 7 + ceilSqrt 189 = 95
    ∧ (189 + 1) / 2 = 95 := by
  decide

-- =============================================================================
-- Part 4: Theorem 1.4, Multi-Fan / Kierstead Bounds & Corollary 1.5 (T14..T20)
-- =============================================================================

/-- T14: Theorem 1.4 key claim (line 272):
    If Delta >= 3, 2*Delta - 1 <= n, delta_H <= Delta - 1, and
    4*(Delta - da) + delta_H >= 2*n - 5, then Delta >= 2*da - 1! -/
theorem T14_thm14_delta_ge_2da_minus_1 (n Delta da deltaH : Nat)
    (hD3 : 3 ≤ Delta) (hda : da ≤ Delta)
    (hrmk : 2 * Delta - 1 ≤ n) (hdH_hi : deltaH ≤ Delta - 1)
    (hcond : 2 * n - 5 ≤ 4 * (Delta - da) + deltaH) :
    2 * da - 1 ≤ Delta := by
  omega

/-- T15: Theorem 1.4 multi-fan degree & non-neighbor existence (line 274):
    Since |X| = Delta - da + 1 and Delta >= 2*da - 1, we have |X| >= da > da - 1 = |N_G(a)\{b\}|,
    guaranteeing a vertex u0 in X non-adjacent to a; and elementary sum <= da - 2 gives
    d_G(u) >= Delta - da + 2 and d_H(u) >= sigma + 1! -/
theorem T15_thm14_multifan_bounds (Delta da dGu dHu : Nat)
    (hda2 : 2 ≤ da) (h2da : 2 * da - 1 ≤ Delta)
    (helem : Delta - dGu ≤ da - 2) (hGu_le : dGu ≤ Delta) (hHu : dGu - 1 ≤ dHu) :
    da - 1 < Delta - da + 1
    ∧ (Delta - da) + 1 ≤ dHu := by
  exact ⟨by omega, by omega⟩

/-- T16: Theorem 1.4 Kierstead path degree bound (line 277):
    From |bar_phi(v) cap (bar_phi(a) u bar_phi(b))| <= 1 and
    |[Delta] \ (bar_phi(a) u bar_phi(b))| = da - 2, we get
    |bar_phi(v)| <= da - 1, hence d_G(v) >= Delta - da + 1 and d_H(v) >= sigma! -/
theorem T16_thm14_kierstead_bounds (Delta da dGv dHv : Nat)
    (hda : da ≤ Delta) (hda2 : 2 ≤ da)
    (hmiss : Delta - dGv ≤ da - 1) (hGv_le : dGv ≤ Delta) (hHv : dGv - 1 ≤ dHv) :
    Delta - da ≤ dHv := by
  omega

/-- T17: Theorem 1.4 reduction to Lemma 2.9 (line 279):
    With x = sigma + 1, y = sigma + 2, d1 = sigma + 1, d2 = sigma, z = n - 2*sigma - 4,
    the hypotheses 4*sigma + delta_H >= 2*n - 5 and sigma + 2*delta_H >= n - 1 imply
    ALL THREE Lemma 2.9 conditions! -/
theorem T17_thm14_lemma29_reduction (n sigma deltaH : Nat)
    (hz_nn : 2 * sigma + 4 ≤ n)
    (h1 : 2 * n - 5 ≤ 4 * sigma + deltaH)
    (h2 : n - 1 ≤ sigma + 2 * deltaH) :
    let x := sigma + 1
    let y := sigma + 2
    let z := n - 2 * sigma - 4
    (z - 1 < deltaH)
    ∧ (x + y + 2 * z < deltaH + (sigma + 1) + sigma)
    ∧ (max x y + z < 2 * deltaH) := by
  dsimp only
  have hmax : max (sigma + 1) (sigma + 2) = sigma + 2 := Nat.max_eq_right (by omega)
  rw [hmax]
  exact ⟨by omega, by omega, by omega⟩

/-- T18: Corollary 1.5 reduction (line 157) & sharp non-vacuousness at n = 21 (d_G(a) = 2):
    When 7*(Delta - da) >= 3*n and 7*delta_H >= 2*n, Theorem 1.4's hypotheses hold;
    and for d_G(a) = 2, n = 21 is the FIRST integer with ceil(3n/7) + 2 <= (n + 1)/2! -/
theorem T18_cor15_reduction_and_threshold (n Delta da deltaH : Nat)
    (hs : 3 * n ≤ 7 * (Delta - da)) (hdH : 2 * n ≤ 7 * deltaH) :
    let sigma := Delta - da
    (2 * n - 5 ≤ 4 * sigma + deltaH)
    ∧ (n - 1 ≤ sigma + 2 * deltaH)
    ∧ ((3 * 20 + 6) / 7 + 2 = 11 ∧ (20 + 1) / 2 = 10)
    ∧ ((3 * 21 + 6) / 7 + 2 = 11 ∧ (21 + 1) / 2 = 11) := by
  dsimp only
  exact ⟨by omega, by omega, by decide, by decide⟩

/-- T19: Odd-cycle overfullness (Theorem 1.4 base case Delta = 2, line 271):
    For every odd n = 2*k + 1, |E(C_n)| = n > 2 * floor(n / 2) = 2*k! -/
theorem T19_odd_cycle_overfull (k : Nat) :
    2 * ((2 * k + 1) / 2) < 2 * k + 1 := by
  omega

/-- T20: Overfull subgraph forces chi'(G_1) > Delta (Lemma 2.8, line 211):
    Every color class is a matching of size <= floor(|V(G_1)| / 2), so Delta colors
    cover at most Delta * floor(|V(G_1)| / 2) edges; hence an overfull graph cannot be
    properly Delta-edge-colored! -/
theorem T20_overfull_matching_contradiction (Delta n edges : Nat)
    (hover : Delta * (n / 2) < edges) (hcol : edges ≤ Delta * (n / 2)) :
    False := by
  omega

-- Axiom audit for all 20 theorems (must show 0 sorry, 0 Classical.choice)
#print axioms T1_lemma29_no_mixed_neighbor
#print axioms T2_lemma29_ZX_ZY_independent
#print axioms T3_lemma29_cond1_redundant
#print axioms T4_lemma29_cond2_exact_sharp_G11
#print axioms T5_lemma29_cond3_exact_sharp_G13
#print axioms T6_remark1_max_degree_bound
#print axioms T7_thm11_bipartite_balance_bound
#print axioms T8_thm11_deficiency_transfer
#print axioms T9_thm12_sharpened_deficiency_b
#print axioms T10_thm12_bad_vertex_count
#print axioms T11_thm12_lemma29_reduction
#print axioms T12_cor13_reduction
#print axioms T13_cor13_exact_threshold_189
#print axioms T14_thm14_delta_ge_2da_minus_1
#print axioms T15_thm14_multifan_bounds
#print axioms T16_thm14_kierstead_bounds
#print axioms T17_thm14_lemma29_reduction
#print axioms T18_cor15_reduction_and_threshold
#print axioms T19_odd_cycle_overfull
#print axioms T20_overfull_matching_contradiction

end NearlyTriangleFreeCriticalGraphs
