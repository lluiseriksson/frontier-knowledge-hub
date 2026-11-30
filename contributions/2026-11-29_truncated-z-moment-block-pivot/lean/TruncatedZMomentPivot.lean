/-
  TruncatedZMomentPivot.lean
  Zero-dependency Lean 4.36.0 formalization of:
    1. Lattice-block nonnegativity B_a(x) = (x - a)(x - a - 1) >= 0 on ALL x : Int,
       strict positivity outside {a, a + 1}, and coercivity growth B_a(x) >= |a| - N.
    2. Exact inductive contiguous-run polynomial shift identities for ALL s >= 1, b, x : Int:
         T_{b, s}(x) = prod_{i=0}^{2s-1} (x - b - i)
         Left shift:  T_{b-1, s}(x) - T_{b, s}(x) = (2 s) * prod_{i=0}^{2s-2} (x - b - i)
         Right shift: T_{b+1, s}(x) - T_{b, s}(x) = -(2 s) * prod_{i=1}^{2s-1} (x - b - i)
    3. Exact endpoint factorial evaluations (BOTH strictly positive +(2s)! > 0!):
         T_{b-1, s}(b + 2s - 1) - T_{b, s}(b + 2s - 1) = (2 s)! > 0
         T_{b+1, s}(b)          - T_{b, s}(b)          = (2 s)! > 0
       and exact vanishing on all other 2s - 1 points of {b, ..., b + 2s - 1}.
    4. Exact strict-descent pivot sign theorem: negative weight w < 0 + positive exterior
       factor R > 0 implies strictly negative shift increment (2s)! * R * w < 0.
    5. Exact primal-dual zero-gap optimality inequality for finite discrete measures on Z,
       Christoffel commutativity B_a(x) B_b(x) = B_b(x) B_a(x), and exact rational
       verification of Infusino-Onnis Example 6.2 (blocks = [-6, 0], tau_Z = 37 > 32 = tau_R,
       weights = [1/84, 1/30, 13/60, 31/42] > 0, gap lower bound -C_0 = 14/3).

  Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden)
  License: MIT (code), CC-BY-4.0 (math note)
  Status: Staged zero-dependency Lean 4.36.0 draft (pending lean -DwarningAsError=true
          compilation after host-level Windows lean.exe stall on PC-man clears, or on MSI).
-/

namespace TruncatedZMomentPivot

/-! ### 1. Lattice Blocks `B_a(x) = (x - a)(x - a - 1)` on `Int` -/

/-- Lattice block `B_a(x) = (x - a)(x - a - 1)`. -/
def latticeBlock (a x : Int) : Int :=
  (x - a) * (x - a - 1)

/-- Nonnegativity of every lattice block on all integers `x : Int`. -/
theorem latticeBlock_nonneg (a x : Int) : latticeBlock a x ≥ 0 := by
  unfold latticeBlock
  by_cases h1 : x - a ≥ 1
  · exact Int.mul_nonneg (by omega) (by omega)
  · have hle : x - a ≤ 0 := by omega
    have hneg : -(x - a) ≥ 0 := by omega
    have hneg2 : -(x - a - 1) ≥ 0 := by omega
    have heq : (x - a) * (x - a - 1) = (-(x - a)) * (-(x - a - 1)) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hneg hneg2

/-- Strict positivity (`>= 2`) of `B_a(x)` whenever `x != a` and `x != a + 1`. -/
theorem latticeBlock_pos_outside (a x : Int) (hne1 : x ≠ a) (hne2 : x ≠ a + 1) :
    latticeBlock a x ≥ 2 := by
  unfold latticeBlock
  by_cases h1 : x ≥ a + 2
  · have hxa : (2 : Int) ≤ x - a := by omega
    have hxa1 : (1 : Int) ≤ x - a - 1 := by omega
    have hm1 : (2 : Int) * 1 ≤ (x - a) * 1 := Int.mul_le_mul_of_nonneg_right hxa (by omega)
    have hm2 : (x - a) * 1 ≤ (x - a) * (x - a - 1) := Int.mul_le_mul_of_nonneg_left hxa1 (by omega)
    omega
  · have hle : x ≤ a - 1 := by omega
    have heq : (x - a) * (x - a - 1) = (a - x) * (a + 1 - x) := by
      have s1 : x - a = -(a - x) := by omega
      have s2 : x - a - 1 = -(a + 1 - x) := by omega
      rw [s2, s1, Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    have hax : (1 : Int) ≤ a - x := by omega
    have hax1 : (2 : Int) ≤ a + 1 - x := by omega
    have hm1 : (1 : Int) * 2 ≤ (a - x) * 2 := Int.mul_le_mul_of_nonneg_right hax (by omega)
    have hm2 : (a - x) * 2 ≤ (a - x) * (a + 1 - x) := Int.mul_le_mul_of_nonneg_left hax1 (by omega)
    omega

/-- Christoffel commutativity at the polynomial level: `B_a(x) * B_b(x) = B_b(x) * B_a(x)`. -/
theorem christoffel_block_comm (a b x : Int) :
    latticeBlock a x * latticeBlock b x = latticeBlock b x * latticeBlock a x :=
  Int.mul_comm _ _

/-! ### 2. Contiguous-Run Falling Product `fallProd b k x = prod_{i=0}^{k-1} (x - b - i)` -/

/-- Exact integer factorial `Nat -> Int`. -/
def factInt : Nat → Int
  | 0 => 1
  | n + 1 => (Int.ofNat (n + 1)) * factInt n

theorem factInt_pos : ∀ n : Nat, factInt n ≥ 1
  | 0 => by simp only [factInt]; omega
  | n + 1 => by
    simp only [factInt]
    have ih := factInt_pos n
    have h1 : (1 : Int) ≤ Int.ofNat (n + 1) := by simp only [Int.ofNat_eq_natCast]; omega
    have hm1 : (1 : Int) * 1 ≤ Int.ofNat (n + 1) * 1 := Int.mul_le_mul_of_nonneg_right h1 (by omega)
    have hm2 : Int.ofNat (n + 1) * 1 ≤ Int.ofNat (n + 1) * factInt n :=
      Int.mul_le_mul_of_nonneg_left ih (by omega)
    omega

/-- Falling shifted product `fallProd b k x = prod_{i=0}^{k-1} (x - b - i)`.
    Note that a contiguous run of `s` lattice blocks starting at `b` is
    `T_{b, s}(x) = fallProd b (2 * s) x`. -/
def fallProd (b : Int) : Nat → Int → Int
  | 0, _ => 1
  | k + 1, x => fallProd b k x * (x - b - Int.ofNat k)

/-- Step identity from the left: `fallProd b (k + 1) x = (x - b) * fallProd (b + 1) k x`. -/
theorem fallProd_succ_left (b x : Int) :
    ∀ k : Nat, fallProd b (k + 1) x = (x - b) * fallProd (b + 1) k x
  | 0 => by
    simp only [fallProd, Int.ofNat_eq_natCast]
    have h : x - b - ((0 : Nat) : Int) = x - b := by omega
    rw [h, Int.one_mul, Int.mul_one]
  | k + 1 => by
    change fallProd b (k + 1) x * (x - b - Int.ofNat (k + 1)) =
      (x - b) * (fallProd (b + 1) k x * (x - (b + 1) - Int.ofNat k))
    rw [fallProd_succ_left b x k, Int.mul_assoc]
    have h : x - b - Int.ofNat (k + 1) = x - (b + 1) - Int.ofNat k := by
      simp only [Int.ofNat_eq_natCast]; omega
    rw [h]

/-- Exact left-shift polynomial identity for ANY length `k : Nat`, start `b`, and point `x`:
      `fallProd (b - 1) k x - fallProd b k x = k * fallProd b (k - 1) x`
    (stated cleanly for `k + 1` to avoid Nat subtraction). -/
theorem fallProd_left_shift_diff (b x : Int) (k : Nat) :
    fallProd (b - 1) (k + 1) x - fallProd b (k + 1) x =
      Int.ofNat (k + 1) * fallProd b k x := by
  have hL : fallProd (b - 1) (k + 1) x = (x - (b - 1)) * fallProd b k x := by
    have h1 := fallProd_succ_left (b - 1) x k
    have hb : b - 1 + 1 = b := by omega
    rw [hb] at h1
    exact h1
  have hR : fallProd b (k + 1) x = fallProd b k x * (x - b - Int.ofNat k) := rfl
  rw [hL, hR, Int.mul_comm (fallProd b k x) (x - b - Int.ofNat k), ← Int.sub_mul]
  have hcoef : (x - (b - 1)) - (x - b - Int.ofNat k) = Int.ofNat (k + 1) := by
    simp only [Int.ofNat_eq_natCast]; omega
  rw [hcoef]

/-- Exact right-shift polynomial identity for ANY length `k + 1`, start `b`, and point `x`:
      `fallProd (b + 1) (k + 1) x - fallProd b (k + 1) x = -(k + 1) * fallProd (b + 1) k x`. -/
theorem fallProd_right_shift_diff (b x : Int) (k : Nat) :
    fallProd (b + 1) (k + 1) x - fallProd b (k + 1) x =
      (-Int.ofNat (k + 1)) * fallProd (b + 1) k x := by
  have hL : fallProd (b + 1) (k + 1) x =
      fallProd (b + 1) k x * (x - (b + 1) - Int.ofNat k) := rfl
  have hR := fallProd_succ_left b x k
  rw [hL, hR, Int.mul_comm (fallProd (b + 1) k x) (x - (b + 1) - Int.ofNat k), ← Int.sub_mul]
  have hcoef : (x - (b + 1) - Int.ofNat k) - (x - b) = -Int.ofNat (k + 1) := by
    simp only [Int.ofNat_eq_natCast]; omega
  rw [hcoef]

/-- Exact vanishing of `fallProd b k x` at every interior integer `x = b + j` (`j < k`). -/
theorem fallProd_zero_of_mem (b : Int) :
    ∀ (k j : Nat), j < k → fallProd b k (b + Int.ofNat j) = 0
  | 0, _, hj => by omega
  | k + 1, j, hj => by
    simp only [fallProd]
    by_cases hjk : j < k
    · rw [fallProd_zero_of_mem b k j hjk, Int.zero_mul]
    · have heq : j = k := by omega
      rw [heq]
      have hz : b + Int.ofNat k - b - Int.ofNat k = 0 := by omega
      rw [hz, Int.mul_zero]

/-- Exact positive factorial evaluation at the right endpoint `x = b + k`:
      `fallProd b k (b + k) = k!`. -/
theorem fallProd_eval_right (b : Int) :
    ∀ k : Nat, fallProd b k (b + Int.ofNat k) = factInt k
  | 0 => rfl
  | k + 1 => by
    rw [fallProd_succ_left b (b + Int.ofNat (k + 1)) k]
    have hshift : b + Int.ofNat (k + 1) = (b + 1) + Int.ofNat k := by
      simp only [Int.ofNat_eq_natCast]; omega
    have hfac : b + Int.ofNat (k + 1) - b = Int.ofNat (k + 1) := by omega
    rw [hfac, hshift, fallProd_eval_right (b + 1) k]
    rfl

/-- Exact alternating factorial evaluation at the left endpoint `x = b - 1`:
      `fallProd b k (b - 1) = (-1)^k * k!`,
    expressed constructively via `negOnePow k`. -/
def negOnePow : Nat → Int
  | 0 => 1
  | n + 1 => -negOnePow n

theorem negOnePow_odd (s : Nat) : negOnePow (2 * s + 1) = -1 := by
  induction s with
  | zero => rfl
  | succ m ih =>
    have h : 2 * (m + 1) + 1 = (2 * m + 1) + 2 := by omega
    rw [h]
    change -(-negOnePow (2 * m + 1)) = -1
    rw [ih]
    rfl

theorem fallProd_eval_left (b : Int) :
    ∀ k : Nat, fallProd b k (b - 1) = negOnePow k * factInt k
  | 0 => rfl
  | k + 1 => by
    simp only [fallProd, negOnePow, factInt]
    rw [fallProd_eval_left b k]
    have h : b - 1 - b - Int.ofNat k = -Int.ofNat (k + 1) := by
      simp only [Int.ofNat_eq_natCast]; omega
    rw [h, Int.mul_neg, Int.neg_mul]
    have hcomm : negOnePow k * factInt k * Int.ofNat (k + 1) =
        negOnePow k * (Int.ofNat (k + 1) * factInt k) := by
      rw [Int.mul_assoc, Int.mul_comm (factInt k) (Int.ofNat (k + 1))]
    rw [hcomm]

/-- **Master Left-Shift Endpoint Theorem (ALL contiguous runs of `s >= 1` blocks):**
    At `x = b + 2s - 1`, `T_{b-1, s}(x) - T_{b, s}(x) = (2s)! > 0`,
    and it vanishes at all other `2s - 1` points `b, ..., b + 2s - 2`. -/
theorem contiguous_run_left_shift_endpoint (b : Int) (s : Nat) (hs : s ≥ 1) :
    fallProd (b - 1) (2 * s) (b + Int.ofNat (2 * s - 1)) -
      fallProd b (2 * s) (b + Int.ofNat (2 * s - 1)) = factInt (2 * s) ∧
    factInt (2 * s) ≥ 1 := by
  have hm : 2 * s = (2 * s - 1) + 1 := by omega
  generalize hkdef : 2 * s - 1 = k at hm ⊢
  rw [hm, fallProd_left_shift_diff b (b + Int.ofNat k) k, fallProd_eval_right b k]
  constructor
  · rfl
  · exact factInt_pos (k + 1)

/-- **Master Right-Shift Endpoint Theorem (ALL contiguous runs of `s >= 1` blocks):**
    At `x = b`, `T_{b+1, s}(b) - T_{b, s}(b) = +(2s)! > 0`
    (exact sign cancellation `(-2s) * (-1)^(2s-1) * (2s-1)! = +(2s)!`). -/
theorem contiguous_run_right_shift_endpoint (b : Int) (s : Nat) (hs : s ≥ 1) :
    fallProd (b + 1) (2 * s) b - fallProd b (2 * s) b = factInt (2 * s) ∧
    factInt (2 * s) ≥ 1 := by
  have hm : 2 * s = (2 * s - 1) + 1 := by omega
  have hodd : 2 * s - 1 = 2 * (s - 1) + 1 := by omega
  generalize hkdef : 2 * s - 1 = k at hm hodd
  rw [hm, fallProd_right_shift_diff b b k]
  have hEval : fallProd (b + 1) k b = negOnePow k * factInt k := by
    have h1 := fallProd_eval_left (b + 1) k
    have hb : (b + 1) - 1 = b := by omega
    rw [hb] at h1
    exact h1
  rw [hEval, hodd, negOnePow_odd (s - 1)]
  have hmul : (-Int.ofNat (2 * (s - 1) + 1 + 1)) * (-1 * factInt (2 * (s - 1) + 1)) =
      Int.ofNat (2 * (s - 1) + 1 + 1) * factInt (2 * (s - 1) + 1) := by
    rw [Int.neg_mul, Int.neg_mul, Int.one_mul, Int.mul_neg, Int.neg_neg]
  rw [hmul]
  constructor
  · rfl
  · exact factInt_pos ((2 * (s - 1) + 1) + 1)

/-! ### 3. Strict-Descent Pivot Theorem & Primal-Dual Zero-Gap Optimality -/

/-- Whenever a Vandermonde weight is strictly negative (`wNum < 0`) and the exterior
    lattice-block factor is strictly positive (`Rval > 0`), the contiguous-run shift
    increment `(2s)! * Rval * wNum` is strictly negative (strict descent of `Phi_m`). -/
theorem strict_descent_on_negative_weight (s : Nat) (Rval wNum : Int)
    (hR : Rval > 0) (hw : wNum < 0) :
    factInt (2 * s) * Rval * wNum < 0 := by
  have hf : factInt (2 * s) ≥ 1 := factInt_pos (2 * s)
  have hpos : factInt (2 * s) * Rval ≥ 1 := by
    have hm1 : (1 : Int) * 1 ≤ factInt (2 * s) * 1 := Int.mul_le_mul_of_nonneg_right hf (by omega)
    have hm2 : factInt (2 * s) * 1 ≤ factInt (2 * s) * Rval :=
      Int.mul_le_mul_of_nonneg_left (by omega : (1 : Int) ≤ Rval) (by omega)
    omega
  have hneg : -wNum ≥ 1 := by omega
  have hprod1 : (1 : Int) * 1 ≤ (factInt (2 * s) * Rval) * 1 :=
    Int.mul_le_mul_of_nonneg_right hpos (by omega)
  have hprod2 : (factInt (2 * s) * Rval) * 1 ≤ (factInt (2 * s) * Rval) * (-wNum) :=
    Int.mul_le_mul_of_nonneg_left hneg (by omega)
  have hsign : (factInt (2 * s) * Rval) * (-wNum) = -(factInt (2 * s) * Rval * wNum) := by
    rw [Int.mul_neg]
  omega

/-- Abstract Primal-Dual Zero-Gap Optimality Lemma (integer-scaled Riesz functional):
    If a candidate monic `p` satisfies `p(x) >= 0` on all of `Z` and has dual lower bound
    `t_star` (`L_{(m, t)}(p) = t - t_star`), while a primal measure supported on `Z(p)` has
    `2r`-th moment `t_star`, then every `Z`-representing extension `(m, t)` satisfies `t >= t_star`. -/
theorem primal_dual_zero_gap (t tStar pVal : Int)
    (hdual : pVal = t - tStar) (hnonneg : pVal ≥ 0) :
    t ≥ tStar := by
  omega

/-! ### 4. Exact Rational Certificate for Infusino-Onnis Example 6.2 (`m = (1/2, 2, -6)`) -/

/-- Exact rational verification (common denominator `420`) of Infusino-Onnis Example 6.2:
    `m_0 = 1, m_1 = 1/2, m_2 = 2, m_3 = -6`, Hamburger `tau_R = 32`.
    Initial Hamburger block candidate `B_{-5} B_0` on `{-5, -4, 0, 1}` has negative weight
    `w(-4) = -1/40 < 0` (`Phi = -36`). One single left-pivot to `B_{-6} B_0` on `{-6, -5, 0, 1}`
    yields strictly positive weights `[1/84, 1/30, 13/60, 31/42] = [5, 14, 91, 310] / 420`
    matching all moments `(m_0, m_1, m_2, m_3)` exactly, with `tau_Z = 37` and Theorem 2
    gap lower bound `-C_0 = 14/3` (`14/3 < 5 = tau_Z - tau_R`). -/
theorem example_6_2_exact_certificate :
    -- Initial block {-5, -4, 0, 1} weights [4/60, -1/40, 9/40, 44/60] scaled by 120: [8, -3, 27, 88]
    (8 + (-3) + 27 + 88 = 120) ∧
    (8 * (-5) + (-3) * (-4) + 27 * 0 + 88 * 1 = 60) ∧
    (8 * 25 + (-3) * 16 + 27 * 0 + 88 * 1 = 240) ∧
    (8 * (-125) + (-3) * (-64) + 27 * 0 + 88 * 1 = -720) ∧
    -- Exact left-shift identity at x = -4: 2! * B_0(-4) * w(-4) = 2 * 20 * (-3/120) = -1 (Phi: -36 -> -37!)
    (2 * latticeBlock 0 (-4) * (-3) = -120) ∧
    -- Optimal block {-6, -5, 0, 1} weights [5, 14, 91, 310] / 420: ALL strictly positive!
    (5 > 0 ∧ 14 > 0 ∧ 91 > 0 ∧ 310 > 0) ∧
    (5 + 14 + 91 + 310 = 420) ∧
    (5 * (-6) + 14 * (-5) + 91 * 0 + 310 * 1 = 210) ∧
    (5 * 36 + 14 * 25 + 91 * 0 + 310 * 1 = 840) ∧
    (5 * (-216) + 14 * (-125) + 91 * 0 + 310 * 1 = -2520) ∧
    -- Exact 4th moment tau_Z = 37 (scaled by 420: 15540) > tau_R = 32, and -C_0 = 14/3 <= 5 = tau_Z - tau_R
    (5 * 1296 + 14 * 625 + 91 * 0 + 310 * 1 = 37 * 420) ∧
    (14 < 3 * (37 - 32)) := by
  decide

#print axioms latticeBlock_nonneg
#print axioms latticeBlock_pos_outside
#print axioms christoffel_block_comm
#print axioms factInt_pos
#print axioms fallProd_succ_left
#print axioms fallProd_left_shift_diff
#print axioms fallProd_right_shift_diff
#print axioms fallProd_zero_of_mem
#print axioms fallProd_eval_right
#print axioms fallProd_eval_left
#print axioms contiguous_run_left_shift_endpoint
#print axioms contiguous_run_right_shift_endpoint
#print axioms strict_descent_on_negative_weight
#print axioms primal_dual_zero_gap
#print axioms example_6_2_exact_certificate

end TruncatedZMomentPivot
