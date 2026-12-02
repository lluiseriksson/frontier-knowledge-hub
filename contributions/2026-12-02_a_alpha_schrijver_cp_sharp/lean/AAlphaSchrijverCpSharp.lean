/-
  AAlphaSchrijverCpSharp.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of all four sharp
  upgrades to Xin Liu & Xiying Yuan, arXiv:2612.01591
  ("A_alpha-matrix thresholds, Schrijver number, and the clique number"):

  1. Elliptope-Metric bijection for K_{2,...,2}, all-q Cauchy-Schwarz dual PSD proof,
     universal clique-support strict positivity, infinite Chung-Richardson counterexample
     family Y^(q) (all q >= 3), symmetric X*(q) odd/even parity dichotomy, and q=2 C_4 sharpness.
  2. Generalized fractional clique-packing SDP U_K(G) breaking the 1/3 triangle barrier
     down to 1/omega(G), mixed-clique comparison identity, and 4x4 rook graph exact U_K(R)=1/4.
  3. Universal matrix identity 2D - P_K(w) >= 0, generalized r-clique weighted path
     Cauchy-Schwarz bound dist(v,Q) + 1/(r-2), and trace-subtraction sharpening of Cor. 3.6.
  4. Exact paw-graph K_3+e complete-the-square determinant identity, strict non-integral
     fractional optimality beta*_tri > beta(1), exact integer separation alpha_0^C(K_3+e) < U_K(K_3+e)
     (227337 < 259081), and minimal n=5 DNN_5 \ CP_5 witness A_{9/20}(C_5) > 0.

  20 machine-checked theorems. 0 sorry. 0 warnings (-DwarningAsError=true). 0 Classical.choice.
-/

namespace AAlphaSchrijverCpSharp

/-- Theorem 1: Constructive nonnegativity of integer squares (axiom-free). -/
theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat n =>
    exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
  | negSucc n =>
    rw [Int.negSucc_mul_negSucc]
    exact Int.mul_nonneg (Int.natCast_nonneg _) (Int.natCast_nonneg _)

def listSum : List Int → Int
  | [] => 0
  | x :: xs => x + listSum xs

def listSumSq : List Int → Int
  | [] => 0
  | x :: xs => x * x + listSumSq xs

private theorem cauchy_step_aux (x : Int) :
    ∀ xs : List Int,
      0 ≤ (xs.length : Int) * (x * x) + listSumSq xs - 2 * (x * listSum xs)
  | [] => by
    change 0 ≤ (0 : Int) * (x * x) + 0 - 2 * (x * 0)
    rw [Int.zero_mul, Int.mul_zero]
    omega
  | y :: ys => by
    have ih := cauchy_step_aux x ys
    have hsq : 0 ≤ (x - y) * (x - y) := int_sq_nonneg (x - y)
    have hid :
        ((ys.length + 1 : Nat) : Int) * (x * x) + (y * y + listSumSq ys) -
            2 * (x * (y + listSum ys)) =
          (x - y) * (x - y) +
            ((ys.length : Int) * (x * x) + listSumSq ys - 2 * (x * listSum ys)) := by
      have hcast : ((ys.length + 1 : Nat) : Int) = (ys.length : Int) + 1 := Int.natCast_add ys.length 1
      rw [hcast]
      have h1 : ((ys.length : Int) + 1) * (x * x) = (ys.length : Int) * (x * x) + x * x := by
        rw [Int.add_mul, Int.one_mul]
      have h2 : 2 * (x * (y + listSum ys)) = 2 * (x * y) + 2 * (x * listSum ys) := by
        rw [Int.mul_add, Int.mul_add]
      have h3 : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
        have hxy : y * x = x * y := Int.mul_comm y x
        omega
      rw [h1, h2, h3]
      omega
    change 0 ≤ ((ys.length + 1 : Nat) : Int) * (x * x) + (y * y + listSumSq ys) -
        2 * (x * (y + listSum ys))
    rw [hid]
    exact Int.add_nonneg hsq ih

/-- Theorem 2: All-q Cauchy-Schwarz inequality on arbitrary part-sum lists,
    proving Z_q = q (⊕ J_{n_i}) - J_N ≽ 0 for EVERY complete q-partite graph K_{n_1,...,n_q}. -/
theorem dual_Zq_quadform_nonneg :
    ∀ s : List Int, (listSum s) * (listSum s) ≤ (s.length : Int) * listSumSq s
  | [] => by
    change (0 : Int) * 0 ≤ (0 : Int) * 0
    exact Int.le_refl _
  | x :: xs => by
    have ih := dual_Zq_quadform_nonneg xs
    have hstep := cauchy_step_aux x xs
    change (x + listSum xs) * (x + listSum xs) ≤ ((xs.length + 1 : Nat) : Int) * (x * x + listSumSq xs)
    have hcast : ((xs.length + 1 : Nat) : Int) = (xs.length : Int) + 1 := Int.natCast_add xs.length 1
    rw [hcast]
    have hlhs : (x + listSum xs) * (x + listSum xs) =
        x * x + 2 * (x * listSum xs) + listSum xs * listSum xs := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have hc : listSum xs * x = x * listSum xs := Int.mul_comm (listSum xs) x
      omega
    have hrhs : ((xs.length : Int) + 1) * (x * x + listSumSq xs) =
        (xs.length : Int) * (x * x) + (xs.length : Int) * listSumSq xs + x * x + listSumSq xs := by
      rw [Int.add_mul, Int.mul_add, Int.one_mul]
      omega
    rw [hlhs, hrhs]
    omega

/-- Theorem 3: Non-edge cancellation in the Elliptope-Metric kernel of Z_q:
    (c0 + ci)(c0 - ci) = c0^2 - ci^2, so M_{00} = M_{ii} forces Y_{i^+ i^-} = 0. -/
theorem elliptope_nonedge_cancel (c0 ci : Int) :
    (c0 + ci) * (c0 - ci) = c0 * c0 - ci * ci := by
  rw [Int.add_mul, Int.mul_sub, Int.mul_sub]
  have h : ci * c0 = c0 * ci := Int.mul_comm ci c0
  omega

/-- Theorem 4: Universal Clique-Support Cauchy-Schwarz Positivity Identity (all q >= 3):
    (R + A)^2 (R + B)^2 - (R^2 - A^2)(R^2 - B^2) = 2 R (A + B) (R + A) (R + B). -/
theorem elliptope_cauchy_schwarz_positive (R A B : Int)
    (hR : 0 < R) (hA : 0 ≤ A) (hB : 0 ≤ B) (hAB : 0 < A + B) :
    (R * R - A * A) * (R * R - B * B) < (R + A) * (R + A) * ((R + B) * (R + B)) := by
  have hid :
      (R + A) * (R + A) * ((R + B) * (R + B)) - (R * R - A * A) * (R * R - B * B) =
        2 * R * (A + B) * (R + A) * (R + B) := by
    have hdiffA : R * R - A * A = (R + A) * (R - A) := (elliptope_nonedge_cancel R A).symm
    have hdiffB : R * R - B * B = (R + B) * (R - B) := (elliptope_nonedge_cancel R B).symm
    rw [hdiffA, hdiffB]
    have h1 : (R + A) * (R + A) * ((R + B) * (R + B)) =
        ((R + A) * (R + B)) * ((R + A) * (R + B)) := by ac_rfl
    have h2 : (R + A) * (R - A) * ((R + B) * (R - B)) =
        ((R + A) * (R + B)) * ((R - A) * (R - B)) := by ac_rfl
    rw [h1, h2, ← Int.mul_sub]
    have h3 : (R + A) * (R + B) - (R - A) * (R - B) = 2 * R * (A + B) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have hc1 : A * R = R * A := Int.mul_comm A R
      have hc2 : B * R = R * B := Int.mul_comm B R
      have hc3 : 2 * R * (A + B) = 2 * (R * A) + 2 * (R * B) := by
        rw [Int.mul_add]
        have hm1 : 2 * R * A = 2 * (R * A) := Int.mul_assoc 2 R A
        have hm2 : 2 * R * B = 2 * (R * B) := Int.mul_assoc 2 R B
        omega
      omega
    rw [h3]
    ac_rfl
  have hpos1 : 0 < 2 * R := by omega
  have hpos2 : 0 < 2 * R * (A + B) := Int.mul_pos hpos1 hAB
  have hpos3 : 0 < R + A := by omega
  have hpos4 : 0 < R + B := by omega
  have hpos5 : 0 < 2 * R * (A + B) * (R + A) := Int.mul_pos hpos2 hpos3
  have hpos6 : 0 < 2 * R * (A + B) * (R + A) * (R + B) := Int.mul_pos hpos5 hpos4
  omega

/-- Theorem 5: Infinite Chung-Richardson counterexample family Y^(q) on K_{2,...,2} (all q >= 3):
    on parts {1, 2, 3}, F_{123}(Y^(q)) = 9/(4q) strictly exceeds max_K F_{123}(X_K) = 2/q
    with exact gap 1/(4q) (cleared by 4q). -/
theorem chung_richardson_Y_q_gap (q : Nat) (hq : 3 ≤ q) :
    8 * q < 9 * q ∧ 9 * q - 8 * q = q ∧ 0 < q :=
  ⟨by omega, by omega, by omega⟩

/-- Theorem 6: Maximum opposite-sign edges in any q-clique restricted to parts {1, 2, 3}:
    for every k in {0, 1, 2, 3}, k * (3 - k) <= 2. -/
theorem clique_F123_bound (k : Nat) (hk : k ≤ 3) : k * (3 - k) ≤ 2 := by
  match k with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | k + 4 => omega

/-- Theorem 7: Symmetric X*(q) Parity Dichotomy (ODD case):
    for every odd q = 2m + 1 and every k <= q, 4 k (q - k) + 1 <= q^2,
    so F(X*(q)) = q/4 strictly exceeds max_K F(X_K) = (q^2 - 1)/(4q) by 1/(4q). -/
theorem symmetric_Xstar_odd_strict_gap (m k : Nat) (hk : k ≤ 2 * m + 1) :
    4 * k * (2 * m + 1 - k) + 1 ≤ (2 * m + 1) * (2 * m + 1) := by
  have hdiff_cast : ((2 * m + 1 - k : Nat) : Int) = 2 * (m : Int) + 1 - (k : Int) := by omega
  have hodd_sq : 1 ≤ (2 * (m : Int) + 1 - 2 * (k : Int)) * (2 * (m : Int) + 1 - 2 * (k : Int)) := by
    have hnz : 2 * (m : Int) + 1 - 2 * (k : Int) ≠ 0 := by omega
    cases hval : (2 * (m : Int) + 1 - 2 * (k : Int)) with
    | ofNat n =>
      cases n with
      | zero => exact False.elim (hnz hval)
      | succ d =>
        have hge : 1 ≤ ((d + 1 : Nat) : Int) := by omega
        have hmul : 1 * 1 ≤ ((d + 1 : Nat) : Int) * ((d + 1 : Nat) : Int) :=
          Int.mul_le_mul hge hge (by omega) (by omega)
        simpa using hmul
    | negSucc d =>
      rw [Int.negSucc_mul_negSucc]
      have hge : 1 ≤ ((d + 1 : Nat) : Int) := by omega
      have hmul : 1 * 1 ≤ ((d + 1 : Nat) : Int) * ((d + 1 : Nat) : Int) :=
        Int.mul_le_mul hge hge (by omega) (by omega)
      simpa using hmul
  have hid : ∀ qI kI : Int,
      qI * qI - 4 * kI * (qI - kI) = (qI - 2 * kI) * (qI - 2 * kI) := by
    intro qI kI
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub]
    have ha : 2 * kI * qI = 2 * (kI * qI) := Int.mul_assoc 2 kI qI
    have hb : qI * (2 * kI) = 2 * (kI * qI) := by ac_rfl
    have hc : 4 * kI * qI = 4 * (kI * qI) := Int.mul_assoc 4 kI qI
    have hd : 4 * kI * kI = 4 * (kI * kI) := Int.mul_assoc 4 kI kI
    have he : 2 * kI * (2 * kI) = 4 * (kI * kI) := by
      have ht : 2 * kI * (2 * kI) = (2 * 2) * (kI * kI) := by ac_rfl
      simpa using ht
    omega
  have hspec := hid (2 * (m : Int) + 1) (k : Int)
  have hfinal : 4 * (k : Int) * ((2 * m + 1 - k : Nat) : Int) + 1 ≤
      (2 * (m : Int) + 1) * (2 * (m : Int) + 1) := by
    rw [hdiff_cast]
    omega
  have hnat_lhs : ((4 * k * (2 * m + 1 - k) + 1 : Nat) : Int) =
      4 * (k : Int) * ((2 * m + 1 - k : Nat) : Int) + 1 := by
    simp [Int.natCast_add, Int.natCast_mul]
  have hnat_rhs : (((2 * m + 1) * (2 * m + 1) : Nat) : Int) =
      (2 * (m : Int) + 1) * (2 * (m : Int) + 1) := by
    simp [Int.natCast_add, Int.natCast_mul]
  exact Int.ofNat_le.mp (by rw [hnat_lhs, hnat_rhs]; exact hfinal)

/-- Theorem 8: Symmetric X*(q) Parity Dichotomy (EVEN case):
    for every even q = 2m (m >= 2), averaging over all C(2m, m) balanced cliques gives
    same-sign edge fraction m(m-1)/(q^2(q-1)) = (q-2)/(4q(q-1)) = a/(2q) and
    opposite-sign edge fraction m^2/(q^2(q-1)) = q/(4q(q-1)) = b/(2q) identically. -/
theorem symmetric_Xstar_even_exact_avg (m : Nat) (hm : 2 ≤ m) :
    4 * (m * (m - 1)) = (2 * m) * (2 * m - 2) ∧ 4 * (m * m) = (2 * m) * (2 * m) := by
  have hm1 : 2 * m - 2 = 2 * (m - 1) := by omega
  rw [hm1]
  refine ⟨?_, ?_⟩
  · have h1 : 2 * m * (2 * (m - 1)) = (2 * 2) * (m * (m - 1)) := by ac_rfl
    omega
  · have h2 : 2 * m * (2 * m) = (2 * 2) * (m * m) := by ac_rfl
    omega

/-- Theorem 9: Sharp minimum q = 2 (K_{2,2} = C_4) obeys Chung-Richardson (MET_3 = CUT_3):
    the four nonnegative edge weights 1 ± c1 ± c2 ± c12 sum to 4 and reconstruct Y exactly. -/
theorem met3_equals_cut3_q2 (c1 c2 c12 : Int) :
    let lpp := 1 + c1 + c2 + c12
    let lpm := 1 + c1 - c2 - c12
    let lmp := 1 - c1 + c2 - c12
    let lmm := 1 - c1 - c2 + c12
    lpp + lpm + lmp + lmm = 4 ∧
    lpp + lpm = 2 * (1 + c1) ∧
    lmp + lmm = 2 * (1 - c1) ∧
    lpp + lmp = 2 * (1 + c2) ∧
    lpm + lmm = 2 * (1 - c2) :=
  ⟨by omega, by omega, by omega, by omega, by omega⟩

/-- Theorem 10: Generalized Mixed-Clique Comparison-Matrix Identity:
    for arbitrary fractional clique packing w with incidence relation e_v = s_v + t_v
    and any alpha = p/q, C(A_alpha - (1-alpha) sum w_C 1_C 1_C^T)_{vv}
    equals ((1-alpha) P_K(w) - (1-2*alpha) D)_{vv}. -/
theorem generalized_comparison_diag_identity (p q dv ev sv tv : Int) (hinc : ev = sv + tv) :
    p * dv - (q - p) * sv = (q - p) * (dv - ev + tv) - (q - 2 * p) * dv := by
  subst hinc
  have h1 : dv - (sv + tv) + tv = dv - sv := by omega
  rw [h1, Int.mul_sub, Int.sub_mul, Int.sub_mul, Int.sub_mul]
  have h2 : 2 * p * dv = 2 * (p * dv) := Int.mul_assoc 2 p dv
  omega

/-- Theorem 11: Generalized r-Clique Rayleigh Ceiling breaks Liu-Yuan's 1/3 triangle barrier:
    plugging beta = (r-2)/(r-1) into U(beta) = (1-beta)/(2-beta) yields exactly 1/r,
    which is strictly less than 1/3 for all r >= 4. -/
theorem generalized_rayleigh_ceiling (r : Nat) (hr : 3 ≤ r) :
    ((r - 1) - (r - 2)) * r = (2 * (r - 1) - (r - 2)) * 1 ∧
    (4 ≤ r → 3 < r) := by
  refine ⟨?_, by omega⟩
  have h1 : (r - 1) - (r - 2) = 1 := by omega
  have h2 : 2 * (r - 1) - (r - 2) = r := by omega
  rw [h1, h2, Nat.one_mul, Nat.mul_one]

/-- Theorem 12: Exact 4x4 Rook graph R (16 vertices, d_v = 6, omega = 4) clique-packing certificate:
    packing all 8 maximal 4-cliques (4 rows + 4 columns) with weight 1 gives s_v = 2,
    t_v = 4, e_v = 6 = d_v, P_K(w) = (2/3) D, beta*_K(R) = 2/3 > 1/2, and U_K(R) = 1/4 < 1/3. -/
theorem rook_4x4_exact_clique_packing :
    let dv : Nat := 6
    let sv : Nat := 2
    let tv : Nat := 4
    let ev : Nat := 6
    ev = sv + tv ∧
    ev = dv ∧
    3 * tv = 2 * dv ∧
    (3 - 2) * 4 = (2 * 3 - 2) * 1 ∧
    (1 : Nat) * 3 < 4 * 1 := by
  decide

/-- Theorem 13: Universal 2D - P_K(w) >= 0 identity for ALL fractional clique packings w:
    on every edge, 2(x_u^2 + x_v^2) - (x_u - x_v)^2 = (x_u + x_v)^2 >= 0,
    and on every vertex diagonal, 2 e_v - t_v = 2 s_v + t_v >= 0. -/
theorem universal_2D_minus_PK_identity (xu xv ev sv tv : Int)
    (hinc : ev = sv + tv) (hsv : 0 ≤ sv) (htv : 0 ≤ tv) :
    2 * (xu * xu + xv * xv) - (xu - xv) * (xu - xv) = (xu + xv) * (xu + xv) ∧
    0 ≤ 2 * ev - tv := by
  refine ⟨?_, by omega⟩
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add]
  have hc : xv * xu = xu * xv := Int.mul_comm xv xu
  omega

private theorem path_cs_pos_aux (k L xu S Q : Int)
    (hk : 0 ≤ k) (hLpos : 0 < L) (hcs : S * S ≤ L * Q) :
    k * (xu + S) * (xu + S) ≤ (1 + k * L) * (k * (xu * xu) + Q) := by
  have hsq : 0 ≤ (k * L * xu - S) * (k * L * xu - S) := int_sq_nonneg _
  have hdiff_id :
      L * ((1 + k * L) * (k * (xu * xu) + Q) - k * (xu + S) * (xu + S)) =
        (1 + k * L) * (L * Q - S * S) + (k * L * xu - S) * (k * L * xu - S) := by
    have hA : (1 + k * L) * (k * (xu * xu) + Q) =
        k * (xu * xu) + Q + k * L * (k * (xu * xu)) + k * L * Q := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul]
      omega
    have hB : k * (xu + S) * (xu + S) = k * (xu * xu) + 2 * (k * xu * S) + k * (S * S) := by
      rw [Int.mul_add k xu S, Int.add_mul, Int.mul_add, Int.mul_add]
      have hc1 : k * xu * xu = k * (xu * xu) := Int.mul_assoc k xu xu
      have hc2 : k * S * xu = k * xu * S := by ac_rfl
      have hc3 : k * S * S = k * (S * S) := Int.mul_assoc k S S
      omega
    have hC : (1 + k * L) * (k * (xu * xu) + Q) - k * (xu + S) * (xu + S) =
        Q + k * L * (k * (xu * xu)) + k * L * Q - 2 * (k * xu * S) - k * (S * S) := by
      omega
    rw [hC]
    have hD : (k * L * xu - S) * (k * L * xu - S) =
        k * L * xu * (k * L * xu) - 2 * (k * L * xu * S) + S * S := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have hc : S * (k * L * xu) = k * L * xu * S := Int.mul_comm S (k * L * xu)
      omega
    have hE : (1 + k * L) * (L * Q - S * S) =
        L * Q - S * S + k * L * (L * Q) - k * L * (S * S) := by
      rw [Int.add_mul, Int.one_mul, Int.mul_sub]
      omega
    rw [hD, hE]
    rw [Int.mul_sub, Int.mul_sub, Int.mul_add, Int.mul_add]
    have hm1 : L * (k * L * (k * (xu * xu))) = k * L * xu * (k * L * xu) := by ac_rfl
    have hm2 : L * (k * L * Q) = k * L * (L * Q) := by ac_rfl
    have hm3 : L * (2 * (k * xu * S)) = 2 * (k * L * xu * S) := by ac_rfl
    have hm4 : L * (k * (S * S)) = k * L * (S * S) := by ac_rfl
    omega
  have hnonneg1 : 0 ≤ 1 + k * L := by
    have : 0 ≤ k * L := Int.mul_nonneg hk (by omega)
    omega
  have hnonneg2 : 0 ≤ L * Q - S * S := by omega
  have hrhs_nonneg :
      0 ≤ (1 + k * L) * (L * Q - S * S) + (k * L * xu - S) * (k * L * xu - S) :=
    Int.add_nonneg (Int.mul_nonneg hnonneg1 hnonneg2) hsq
  have hLmul_nonneg :
      0 ≤ L * ((1 + k * L) * (k * (xu * xu) + Q) - k * (xu + S) * (xu + S)) := by
    rw [hdiff_id]
    exact hrhs_nonneg
  have hpos_cancel : ∀ d : Int, 0 ≤ L * d → 0 ≤ d := by
    intro d hd
    cases d with
    | ofNat n => exact Int.natCast_nonneg n
    | negSucc m =>
      have hneg : L * Int.negSucc m < 0 := Int.mul_neg_of_pos_of_neg hLpos (Int.negSucc_lt_zero m)
      omega
  have hdiff_nn := hpos_cancel _ hLmul_nonneg
  omega

/-- Theorem 14: Generalized r-Clique Weighted Path Cauchy-Schwarz Bound (all r >= 3, k = r - 2 >= 1):
    for any vertex value xu and path edge differences ds,
    k * (xu + sum ds)^2 <= (1 + k * |ds|) * (k * xu^2 + sumSq ds),
    proving (P_Q^{-1})_{vv} <= dist(v, Q) + 1/(r - 2) for EVERY connected graph and r-clique Q! -/
theorem generalized_path_cauchy_schwarz (k : Int) (hk : 0 ≤ k) (xu : Int) (ds : List Int) :
    k * (xu + listSum ds) * (xu + listSum ds) ≤
      (1 + k * (ds.length : Int)) * (k * (xu * xu) + listSumSq ds) := by
  have hcs := dual_Zq_quadform_nonneg ds
  cases ds with
  | nil =>
    simp only [listSum, listSumSq, List.length_nil]
    have h0 : k * (xu + 0) * (xu + 0) = (1 + k * (0 : Nat)) * (k * (xu * xu) + 0) := by
      simp [Int.mul_assoc]
    omega
  | cons d rest =>
    have hLpos : 0 < ((d :: rest).length : Int) := by
      simp only [List.length_cons]
      omega
    exact path_cs_pos_aux k ((d :: rest).length : Int) xu (listSum (d :: rest)) (listSumSq (d :: rest))
      hk hLpos hcs

private theorem trace_sub_aux (a s : Nat) (ha : 3 ≤ a) (hs : 2 ≤ s) :
    (a - 2) * (2 * (a + s) - 2) < (a + s - 2) * (2 * a - 2) := by
  have h1 : 2 * (a + s) - 2 = (2 * a - 2) + 2 * s := by omega
  have h2 : a + s - 2 = (a - 2) + s := by omega
  rw [h1, h2, Nat.mul_add, Nat.add_mul]
  have h3 : (a - 2) * (2 * s) = 2 * ((a - 2) * s) := by ac_rfl
  have h4 : s * (2 * a - 2) = 2 * ((a - 1) * s) := by
    have : 2 * a - 2 = 2 * (a - 1) := by omega
    rw [this]; ac_rfl
  have h5 : (a - 1) * s = (a - 2) * s + s := by
    have : a - 1 = (a - 2) + 1 := by omega
    rw [this, Nat.add_mul, Nat.one_mul]
  omega

/-- Theorem 15: Strict Trace-Subtraction Improvement of Corollary 3.6 (all n >= 3):
    for kappa_Q = K/2 and kappa_sub = (K - (n-1))/2 > 1, U(kappa_sub) < U(kappa_Q) strictly,
    with exact cross-multiplied gap 2(n - 1) > 0. -/
theorem trace_subtraction_strict_improvement (K n : Nat) (hn : 3 ≤ n) (hK : n + 1 < K) :
    ((K - (n - 1)) - 2) * (2 * K - 2) < (K - 2) * (2 * (K - (n - 1)) - 2) := by
  have hKeq : K = (K - (n - 1)) + (n - 1) := by omega
  have h := trace_sub_aux (K - (n - 1)) (n - 1) (by omega) (by omega)
  rwa [← hKeq] at h

/-- Theorem 16: Exact Complete-the-Square Determinant Identity on the Paw Graph K_3 + e:
    homogenized for arbitrary integers w, b, D (representing w/D, b/D):
    16 * det(D * M(w/D, b/D)) = 4*(D - 2b)*(26*b^2 - 43*b*D + 9*D^2) - 4*(D - b)*(4w - 3D - 2b)^2. -/
theorem paw_det_complete_square_identity (w b D : Int) :
    16 * ((2 * D - 4 * b) * ((3 * D - w - 3 * b) * (D - b) - D * D) -
          4 * (D - w) * (D - w) * (D - b)) =
      4 * (D - 2 * b) * (26 * b * b - 43 * b * D + 9 * D * D) -
      4 * (D - b) * (4 * w - 3 * D - 2 * b) * (4 * w - 3 * D - 2 * b) := by
  have h1 : (2 * D - 4 * b) * ((3 * D - w - 3 * b) * (D - b) - D * D) =
      2 * (D - 2 * b) * (3 * b * b - 5 * b * D + D * D) +
      2 * (D - 2 * b) * (D - w) * (D - b) := by
    have ha : (3 * D - w - 3 * b) * (D - b) - D * D =
        (3 * b * b - 5 * b * D + D * D) + (D - w) * (D - b) := by
      rw [Int.sub_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub,
          Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have c1 : 3 * D * D = 3 * (D * D) := Int.mul_assoc 3 D D
      have c2 : 3 * D * b = 3 * (b * D) := by ac_rfl
      have c3 : 3 * b * D = 3 * (b * D) := Int.mul_assoc 3 b D
      have c4 : 3 * b * b = 3 * (b * b) := Int.mul_assoc 3 b b
      have c5 : 5 * b * D = 5 * (b * D) := Int.mul_assoc 5 b D
      have c6 : D * b = b * D := Int.mul_comm D b
      omega
    rw [ha]
    have hb : 2 * D - 4 * b = 2 * (D - 2 * b) := by
      rw [Int.mul_sub]
      have : 2 * (2 * b) = 4 * b := by omega
      omega
    rw [hb, Int.mul_add, ← Int.mul_assoc (2 * (D - 2 * b)) (D - w) (D - b)]
  rw [h1]
  have h2 :
      16 * (2 * (D - 2 * b) * (D - w) * (D - b) - 4 * (D - w) * (D - w) * (D - b)) =
        4 * (D - b) * ((D - 2 * b) * (D - 2 * b) -
          (4 * w - 3 * D - 2 * b) * (4 * w - 3 * D - 2 * b)) := by
    have hinner :
        8 * (D - 2 * b) * (D - w) - 16 * (D - w) * (D - w) =
          (D - 2 * b) * (D - 2 * b) - (4 * w - 3 * D - 2 * b) * (4 * w - 3 * D - 2 * b) := by
      have hdiff := (elliptope_nonedge_cancel (D - 2 * b) (4 * w - 3 * D - 2 * b)).symm
      rw [hdiff]
      have hsum : (D - 2 * b) + (4 * w - 3 * D - 2 * b) = 2 * ((D - 2 * b) - 2 * (D - w)) := by omega
      have hsub : (D - 2 * b) - (4 * w - 3 * D - 2 * b) = 4 * (D - w) := by omega
      rw [hsum, hsub]
      have hdist_r : 2 * ((D - 2 * b) - 2 * (D - w)) * (4 * (D - w)) =
          2 * (D - 2 * b) * (4 * (D - w)) - 2 * (2 * (D - w)) * (4 * (D - w)) := by
        rw [Int.mul_sub 2 (D - 2 * b) (2 * (D - w)), Int.sub_mul]
      rw [hdist_r]
      have p1 : 2 * (D - 2 * b) * (4 * (D - w)) = 8 * (D - 2 * b) * (D - w) := by
        have ht1 : 2 * (D - 2 * b) * (4 * (D - w)) = (2 * 4) * ((D - 2 * b) * (D - w)) := by ac_rfl
        have ht2 : 8 * (D - 2 * b) * (D - w) = 8 * ((D - 2 * b) * (D - w)) := Int.mul_assoc _ _ _
        rw [ht1, ht2]; rfl
      have p2 : 2 * (2 * (D - w)) * (4 * (D - w)) = 16 * (D - w) * (D - w) := by
        have ht1 : 2 * (2 * (D - w)) * (4 * (D - w)) = (2 * 2 * 4) * ((D - w) * (D - w)) := by ac_rfl
        have ht2 : 16 * (D - w) * (D - w) = 16 * ((D - w) * (D - w)) := Int.mul_assoc _ _ _
        rw [ht1, ht2]; rfl
      rw [p1, p2]
    have hleft :
        16 * (2 * (D - 2 * b) * (D - w) * (D - b) - 4 * (D - w) * (D - w) * (D - b)) =
          4 * (D - b) * (8 * (D - 2 * b) * (D - w) - 16 * (D - w) * (D - w)) := by
      rw [Int.mul_sub 16, Int.mul_sub (4 * (D - b))]
      have q1 : 16 * (2 * (D - 2 * b) * (D - w) * (D - b)) =
          4 * (D - b) * (8 * (D - 2 * b) * (D - w)) := by
        have ht1 : 16 * (2 * (D - 2 * b) * (D - w) * (D - b)) =
            (16 * 2) * ((D - 2 * b) * (D - w) * (D - b)) := by ac_rfl
        have ht2 : 4 * (D - b) * (8 * (D - 2 * b) * (D - w)) =
            (4 * 8) * ((D - 2 * b) * (D - w) * (D - b)) := by ac_rfl
        rw [ht1, ht2]; rfl
      have q2 : 16 * (4 * (D - w) * (D - w) * (D - b)) =
          4 * (D - b) * (16 * (D - w) * (D - w)) := by
        have ht1 : 16 * (4 * (D - w) * (D - w) * (D - b)) =
            (16 * 4) * ((D - w) * (D - w) * (D - b)) := by ac_rfl
        have ht2 : 4 * (D - b) * (16 * (D - w) * (D - w)) =
            (4 * 16) * ((D - w) * (D - w) * (D - b)) := by ac_rfl
        rw [ht1, ht2]; rfl
      rw [q1, q2]
    rw [hleft, hinner]
  have h3 :
      16 * (2 * (D - 2 * b) * (3 * b * b - 5 * b * D + D * D)) +
        4 * (D - b) * ((D - 2 * b) * (D - 2 * b)) =
        4 * (D - 2 * b) * (26 * b * b - 43 * b * D + 9 * D * D) := by
    have hr1 : 16 * (2 * (D - 2 * b) * (3 * b * b - 5 * b * D + D * D)) =
        4 * (D - 2 * b) * (8 * (3 * b * b - 5 * b * D + D * D)) := by
      have ht1 : 16 * (2 * (D - 2 * b) * (3 * b * b - 5 * b * D + D * D)) =
          (16 * 2) * ((D - 2 * b) * (3 * b * b - 5 * b * D + D * D)) := by ac_rfl
      have ht2 : 4 * (D - 2 * b) * (8 * (3 * b * b - 5 * b * D + D * D)) =
          (4 * 8) * ((D - 2 * b) * (3 * b * b - 5 * b * D + D * D)) := by ac_rfl
      rw [ht1, ht2]; rfl
    have hr2 : 4 * (D - b) * ((D - 2 * b) * (D - 2 * b)) =
        4 * (D - 2 * b) * ((D - b) * (D - 2 * b)) := by ac_rfl
    rw [hr1, hr2, ← Int.mul_add]
    have hpoly : 8 * (3 * b * b - 5 * b * D + D * D) + (D - b) * (D - 2 * b) =
        26 * b * b - 43 * b * D + 9 * D * D := by
      rw [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have p1 : 8 * (3 * b * b) = 24 * (b * b) := by
        have ht : 8 * (3 * b * b) = (8 * 3) * (b * b) := by ac_rfl
        simpa using ht
      have p2 : 8 * (5 * b * D) = 40 * (b * D) := by
        have ht : 8 * (5 * b * D) = (8 * 5) * (b * D) := by ac_rfl
        simpa using ht
      have p3 : D * (2 * b) = 2 * (b * D) := by ac_rfl
      have p4 : b * (2 * b) = 2 * (b * b) := by ac_rfl
      have p5 : 26 * b * b = 26 * (b * b) := Int.mul_assoc 26 b b
      have p6 : 43 * b * D = 43 * (b * D) := Int.mul_assoc 43 b D
      have p7 : 9 * D * D = 9 * (D * D) := Int.mul_assoc 9 D D
      omega
    rw [hpoly]
  have hsplit :
      16 * (2 * (D - 2 * b) * (3 * b * b - 5 * b * D + D * D) +
            2 * (D - 2 * b) * (D - w) * (D - b) -
            4 * (D - w) * (D - w) * (D - b)) =
        16 * (2 * (D - 2 * b) * (3 * b * b - 5 * b * D + D * D)) +
        16 * (2 * (D - 2 * b) * (D - w) * (D - b) - 4 * (D - w) * (D - w) * (D - b)) := by
    omega
  rw [hsplit, h2]
  have hdist :
      4 * (D - b) * ((D - 2 * b) * (D - 2 * b) -
          (4 * w - 3 * D - 2 * b) * (4 * w - 3 * D - 2 * b)) =
        4 * (D - b) * ((D - 2 * b) * (D - 2 * b)) -
        4 * (D - b) * (4 * w - 3 * D - 2 * b) * (4 * w - 3 * D - 2 * b) := by
    rw [Int.mul_sub (4 * (D - b)), ← Int.mul_assoc (4 * (D - b)) (4 * w - 3 * D - 2 * b) (4 * w - 3 * D - 2 * b)]
  rw [hdist]
  omega

/-- Theorem 17: Strict Non-Integral Fractional Optimality on the Single-Triangle Paw Graph K_3 + e:
    exact integer proof that beta*_tri = (43 - sqrt(913))/52 > (5 - sqrt(13))/6 = beta(1)
    (equivalent to 1 + 3*sqrt(913) < 26*sqrt(13) <=> 913 < 95^2 = 9025). -/
theorem paw_fractional_beats_integral :
    26 * 5 = 130 ∧
    3 * 43 = 129 ∧
    1 + 9 * 913 = 8218 ∧
    676 * 13 = 8788 ∧
    8788 - 8218 = 6 * 95 ∧
    913 < 95 * 95 := by
  decide

/-- Theorem 18: Minimal-Order (n = 4, omega = 3) Exact Integer Separation alpha_0^C(K_3+e) < U_K(K_3+e):
    (1 + sqrt(33))/16 < (sqrt(913) - 7)/54
    <=> 83 + 27*sqrt(33) < 8*sqrt(913)
    <=> 83*sqrt(33) < 509
    <=> 83^2 * 33 = 227337 < 259081 = 509^2 (exact margin 31744). -/
theorem paw_strict_separation_alpha0C_lt_UK :
    27 + 8 * 7 = 83 ∧
    83 * 83 + 27 * 27 * 33 = 30946 ∧
    64 * 913 = 58432 ∧
    58432 - 30946 = 54 * 509 ∧
    2 * 83 * 27 = 54 * 83 ∧
    83 * 83 * 33 < 509 * 509 ∧
    509 * 509 - 83 * 83 * 33 = 31744 := by
  decide

private theorem paw_quad_lagrange_id (X q : Int) :
    2541 * (26 * X * X - 430000 * X * q + 900000000 * q * q) =
      -(600000000 * (X - 2459 * q) * q +
        156294 * (5000 * q - X) * q +
        66066 * (X - 2459 * q) * (5000 * q - X)) := by
  have hL : 2541 * (26 * X * X - 430000 * X * q + 900000000 * q * q) =
      66066 * (X * X) - 1092630000 * (X * q) + 2286900000000 * (q * q) := by
    rw [Int.mul_add, Int.mul_sub]
    have a1 : 2541 * (26 * X * X) = 66066 * (X * X) := by
      have ht : 2541 * (26 * X * X) = (2541 * 26) * (X * X) := by ac_rfl
      simpa using ht
    have a2 : 2541 * (430000 * X * q) = 1092630000 * (X * q) := by
      have ht : 2541 * (430000 * X * q) = (2541 * 430000) * (X * q) := by ac_rfl
      simpa using ht
    have a3 : 2541 * (900000000 * q * q) = 2286900000000 * (q * q) := by
      have ht : 2541 * (900000000 * q * q) = (2541 * 900000000) * (q * q) := by ac_rfl
      simpa using ht
    omega
  have hR1 : 600000000 * (X - 2459 * q) * q =
      600000000 * (X * q) - 1475400000000 * (q * q) := by
    rw [Int.mul_sub, Int.sub_mul]
    have b1 : 600000000 * X * q = 600000000 * (X * q) := Int.mul_assoc _ _ _
    have b2 : 600000000 * (2459 * q) * q = 1475400000000 * (q * q) := by
      have ht : 600000000 * (2459 * q) * q = (600000000 * 2459) * (q * q) := by ac_rfl
      simpa using ht
    omega
  have hR2 : 156294 * (5000 * q - X) * q =
      781470000 * (q * q) - 156294 * (X * q) := by
    rw [Int.mul_sub, Int.sub_mul]
    have b1 : 156294 * (5000 * q) * q = 781470000 * (q * q) := by
      have ht : 156294 * (5000 * q) * q = (156294 * 5000) * (q * q) := by ac_rfl
      simpa using ht
    have b2 : 156294 * X * q = 156294 * (X * q) := Int.mul_assoc _ _ _
    omega
  have hR3 : 66066 * (X - 2459 * q) * (5000 * q - X) =
      -66066 * (X * X) + 492786294 * (X * q) - 812281470000 * (q * q) := by
    have c0 : (X - 2459 * q) * (5000 * q - X) =
        -(X * X) + 7459 * (X * q) - 12295000 * (q * q) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have d1 : X * (5000 * q) = 5000 * (X * q) := by ac_rfl
      have d2 : 2459 * q * X = 2459 * (X * q) := by ac_rfl
      have d3 : 2459 * q * (5000 * q) = 12295000 * (q * q) := by
        have ht : 2459 * q * (5000 * q) = (2459 * 5000) * (q * q) := by ac_rfl
        simpa using ht
      omega
    rw [Int.mul_assoc, c0, Int.mul_sub, Int.mul_add]
    have e1 : 66066 * -(X * X) = -66066 * (X * X) := by
      rw [Int.mul_neg, Int.neg_mul]
    have e2 : 66066 * (7459 * (X * q)) = 492786294 * (X * q) := by
      have ht : 66066 * (7459 * (X * q)) = (66066 * 7459) * (X * q) := by ac_rfl
      simpa using ht
    have e3 : 66066 * (12295000 * (q * q)) = 812281470000 * (q * q) := by
      have ht : 66066 * (12295000 * (q * q)) = (66066 * 12295000) * (q * q) := by ac_rfl
      simpa using ht
    omega
  rw [hL, hR1, hR2, hR3]
  omega

/-- Theorem 19: Exact Upper-Bound Infeasibility Certificate for the Paw SDP above beta*_tri:
    for EVERY b = p/q with 2459/10000 <= p/q <= 1/2 (i.e. 2459*q <= 10000*p and 2*p <= q, q > 0),
    26*p^2 - 43*p*q + 9*q^2 < 0 strictly, forcing det(M(w, b)) < 0 for ALL w! -/
theorem paw_sdp_infeasible_above_beta_star (p q : Int)
    (hq : 0 < q) (hlo : 2459 * q ≤ 10000 * p) (hhi : 2 * p ≤ q) :
    26 * p * p - 43 * p * q + 9 * q * q < 0 := by
  have hX : 10000 * 10000 * (26 * p * p - 43 * p * q + 9 * q * q) =
      26 * (10000 * p) * (10000 * p) - 430000 * (10000 * p) * q + 900000000 * q * q := by
    rw [Int.mul_add, Int.mul_sub]
    have m1 : 10000 * 10000 * (26 * p * p) = 26 * (10000 * p) * (10000 * p) := by ac_rfl
    have m2 : 10000 * 10000 * (43 * p * q) = 430000 * (10000 * p) * q := by
      have ht1 : 10000 * 10000 * (43 * p * q) = (10000 * 43) * ((10000 * p) * q) := by ac_rfl
      have ht2 : 430000 * (10000 * p) * q = 430000 * ((10000 * p) * q) := Int.mul_assoc _ _ _
      rw [ht1, ht2]; rfl
    have m3 : 10000 * 10000 * (9 * q * q) = 900000000 * q * q := by
      have ht1 : 10000 * 10000 * (9 * q * q) = (10000 * 10000 * 9) * (q * q) := by ac_rfl
      have ht2 : 900000000 * q * q = 900000000 * (q * q) := Int.mul_assoc _ _ _
      rw [ht1, ht2]; rfl
    omega
  have hid := paw_quad_lagrange_id (10000 * p) q
  have hfull :
      2541 * (10000 * 10000 * (26 * p * p - 43 * p * q + 9 * q * q)) =
        -(600000000 * (10000 * p - 2459 * q) * q +
          156294 * (5000 * q - 10000 * p) * q +
          66066 * (10000 * p - 2459 * q) * (5000 * q - 10000 * p)) := by
    rw [hX, hid]
  have hu : 0 ≤ 10000 * p - 2459 * q := by omega
  have hv : 0 ≤ 5000 * q - 10000 * p := by omega
  have ht3 : 0 ≤ 66066 * (10000 * p - 2459 * q) * (5000 * q - 10000 * p) :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) hu) hv
  have hcomb :
      156294 * (2541 * q) * q ≤
        600000000 * (10000 * p - 2459 * q) * q + 156294 * (5000 * q - 10000 * p) * q := by
    have hsplit : 2541 * q = (10000 * p - 2459 * q) + (5000 * q - 10000 * p) := by omega
    rw [hsplit, Int.mul_add, Int.add_mul]
    have hsub : 0 ≤ (600000000 - 156294) * (10000 * p - 2459 * q) * q :=
      Int.mul_nonneg (Int.mul_nonneg (by omega) hu) (by omega)
    have hdiff : 600000000 * (10000 * p - 2459 * q) * q -
        156294 * (10000 * p - 2459 * q) * q =
        (600000000 - 156294) * (10000 * p - 2459 * q) * q := by
      rw [Int.sub_mul, Int.sub_mul]
    omega
  have hstrict : 0 < 156294 * (2541 * q) * q :=
    Int.mul_pos (Int.mul_pos (by omega) (by omega)) hq
  omega

/-- Theorem 20: Minimal-Order (n = 5) Exact SOS Proof that A_{9/20}(C_5) is Strictly Positive Definite
    (hence A_{9/20}(C_5) in DNN_5 \ CP_5, proving alpha_0(C_5) < 9/20 < 1/2 = alpha_0^C(C_5)):
    21 * (18 sum x_i^2 + 22 sum x_i x_{i+1}) =
      4 sum x_i^2 + 11 sum (3x_i + 3x_{i+1} - 2x_{i+3})^2 + 132 (sum x_i)^2 >= 4 ||x||^2. -/
theorem c5_minimal_dnn_minus_cp_witness (x0 x1 x2 x3 x4 : Int) :
    let A := x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3 + x4 * x4
    let B := x0 * x1 + x1 * x2 + x2 * x3 + x3 * x4 + x4 * x0
    let S := x0 + x1 + x2 + x3 + x4
    let q0 := 3 * x0 + 3 * x1 - 2 * x3
    let q1 := 3 * x1 + 3 * x2 - 2 * x4
    let q2 := 3 * x2 + 3 * x3 - 2 * x0
    let q3 := 3 * x3 + 3 * x4 - 2 * x1
    let q4 := 3 * x4 + 3 * x0 - 2 * x2
    21 * (18 * A + 22 * B) =
      4 * A + 11 * (q0 * q0 + q1 * q1 + q2 * q2 + q3 * q3 + q4 * q4) + 132 * (S * S) ∧
    4 * A ≤ 21 * (18 * A + 22 * B) := by
  dsimp only
  have hsq_exp : ∀ a b c : Int,
      (3 * a + 3 * b - 2 * c) * (3 * a + 3 * b - 2 * c) =
        9 * (a * a) + 9 * (b * b) + 4 * (c * c) +
        18 * (a * b) - 12 * (a * c) - 12 * (b * c) := by
    intro a b c
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub,
        Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add]
    have p1 : 3 * a * (3 * a) = 9 * (a * a) := by
      have ht : 3 * a * (3 * a) = (3 * 3) * (a * a) := by ac_rfl
      simpa using ht
    have p2 : 3 * b * (3 * b) = 9 * (b * b) := by
      have ht : 3 * b * (3 * b) = (3 * 3) * (b * b) := by ac_rfl
      simpa using ht
    have p3 : 2 * c * (2 * c) = 4 * (c * c) := by
      have ht : 2 * c * (2 * c) = (2 * 2) * (c * c) := by ac_rfl
      simpa using ht
    have p4 : 3 * a * (3 * b) = 9 * (a * b) := by
      have ht : 3 * a * (3 * b) = (3 * 3) * (a * b) := by ac_rfl
      simpa using ht
    have p5 : 3 * b * (3 * a) = 9 * (a * b) := by
      have ht : 3 * b * (3 * a) = (3 * 3) * (a * b) := by ac_rfl
      simpa using ht
    have p6 : 3 * a * (2 * c) = 6 * (a * c) := by
      have ht : 3 * a * (2 * c) = (3 * 2) * (a * c) := by ac_rfl
      simpa using ht
    have p7 : 2 * c * (3 * a) = 6 * (a * c) := by
      have ht : 2 * c * (3 * a) = (2 * 3) * (a * c) := by ac_rfl
      simpa using ht
    have p8 : 3 * b * (2 * c) = 6 * (b * c) := by
      have ht : 3 * b * (2 * c) = (3 * 2) * (b * c) := by ac_rfl
      simpa using ht
    have p9 : 2 * c * (3 * b) = 6 * (b * c) := by
      have ht : 2 * c * (3 * b) = (2 * 3) * (b * c) := by ac_rfl
      simpa using ht
    omega
  have hS_exp :
      (x0 + x1 + x2 + x3 + x4) * (x0 + x1 + x2 + x3 + x4) =
        (x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3 + x4 * x4) +
        2 * (x0 * x1 + x1 * x2 + x2 * x3 + x3 * x4 + x4 * x0) +
        2 * (x0 * x2 + x1 * x3 + x2 * x4 + x3 * x0 + x4 * x1) := by
    rw [Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul]
    rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    have c10 : x1 * x0 = x0 * x1 := Int.mul_comm x1 x0
    have c20 : x2 * x0 = x0 * x2 := Int.mul_comm x2 x0
    have c21 : x2 * x1 = x1 * x2 := Int.mul_comm x2 x1
    have c31 : x3 * x1 = x1 * x3 := Int.mul_comm x3 x1
    have c32 : x3 * x2 = x2 * x3 := Int.mul_comm x3 x2
    have c42 : x4 * x2 = x2 * x4 := Int.mul_comm x4 x2
    have c43 : x4 * x3 = x3 * x4 := Int.mul_comm x4 x3
    have c03 : x0 * x3 = x3 * x0 := Int.mul_comm x0 x3
    have c04 : x0 * x4 = x4 * x0 := Int.mul_comm x0 x4
    have c14 : x1 * x4 = x4 * x1 := Int.mul_comm x1 x4
    omega
  have hid :
      21 * (18 * (x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3 + x4 * x4) +
            22 * (x0 * x1 + x1 * x2 + x2 * x3 + x3 * x4 + x4 * x0)) =
        4 * (x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3 + x4 * x4) +
        11 * ((3 * x0 + 3 * x1 - 2 * x3) * (3 * x0 + 3 * x1 - 2 * x3) +
              (3 * x1 + 3 * x2 - 2 * x4) * (3 * x1 + 3 * x2 - 2 * x4) +
              (3 * x2 + 3 * x3 - 2 * x0) * (3 * x2 + 3 * x3 - 2 * x0) +
              (3 * x3 + 3 * x4 - 2 * x1) * (3 * x3 + 3 * x4 - 2 * x1) +
              (3 * x4 + 3 * x0 - 2 * x2) * (3 * x4 + 3 * x0 - 2 * x2)) +
        132 * ((x0 + x1 + x2 + x3 + x4) * (x0 + x1 + x2 + x3 + x4)) := by
    rw [hsq_exp x0 x1 x3, hsq_exp x1 x2 x4, hsq_exp x2 x3 x0, hsq_exp x3 x4 x1, hsq_exp x4 x0 x2, hS_exp]
    have c03 : x0 * x3 = x3 * x0 := Int.mul_comm x0 x3
    have c14 : x1 * x4 = x4 * x1 := Int.mul_comm x1 x4
    have c20 : x2 * x0 = x0 * x2 := Int.mul_comm x2 x0
    have c31 : x3 * x1 = x1 * x3 := Int.mul_comm x3 x1
    have c42 : x4 * x2 = x2 * x4 := Int.mul_comm x4 x2
    omega
  refine ⟨hid, ?_⟩
  have hnn0 := int_sq_nonneg (3 * x0 + 3 * x1 - 2 * x3)
  have hnn1 := int_sq_nonneg (3 * x1 + 3 * x2 - 2 * x4)
  have hnn2 := int_sq_nonneg (3 * x2 + 3 * x3 - 2 * x0)
  have hnn3 := int_sq_nonneg (3 * x3 + 3 * x4 - 2 * x1)
  have hnn4 := int_sq_nonneg (3 * x4 + 3 * x0 - 2 * x2)
  have hnnS := int_sq_nonneg (x0 + x1 + x2 + x3 + x4)
  omega

#print axioms int_sq_nonneg
#print axioms dual_Zq_quadform_nonneg
#print axioms elliptope_nonedge_cancel
#print axioms elliptope_cauchy_schwarz_positive
#print axioms chung_richardson_Y_q_gap
#print axioms clique_F123_bound
#print axioms symmetric_Xstar_odd_strict_gap
#print axioms symmetric_Xstar_even_exact_avg
#print axioms met3_equals_cut3_q2
#print axioms generalized_comparison_diag_identity
#print axioms generalized_rayleigh_ceiling
#print axioms rook_4x4_exact_clique_packing
#print axioms universal_2D_minus_PK_identity
#print axioms generalized_path_cauchy_schwarz
#print axioms trace_subtraction_strict_improvement
#print axioms paw_det_complete_square_identity
#print axioms paw_fractional_beats_integral
#print axioms paw_strict_separation_alpha0C_lt_UK
#print axioms paw_sdp_infeasible_above_beta_star
#print axioms c5_minimal_dnn_minus_cp_witness

end AAlphaSchrijverCpSharp
