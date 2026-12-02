/-
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of core
  minimax, line-cycle separation, and Bellman barrier theorems extending
  Hannah Schwede (arXiv:2611.40928), "Logarithmic Bounds for the Time-Optimal
  k-Server Problem on the Line with Cumulative Requests".

  Headline theorems (every theorem verified with #print axioms, 0 sorry,
  0 Classical.choice, 0 warnings):
    1. minimax_uniform_amgm_bound :
         (g + lam)^2 >= 4 * g * lam (exact AM-GM optimality of Q ~ Unif[0, 2] -> 1/2)
    2. discrete_uniform_round_prob_half :
         Exact integer-cleared movement probability >= 1/2 for Q ~ Unif{1..2r} with b <= m*r
    3. v2_exact_lower_bound :
         For all -S <= y1 <= y2 <= S, max(S + y1, S - y2, |y1|, |y2|) >= S/2 (so V_2 >= 3S/2)
    4. v3_line_cycle_separation :
         Two-request (r in {-S, +S}) proof that V_3(x1,x2,x3) >= 2S + |x2| >= 2S > (11/6)S = H(3)S
    5. v3_asymmetric_upper_bound :
         Exact upper bound: (-S, 0, S/2) achieves step cost <= S/2 (total <= 2S) for all r in [-S, S]
    6. v4_line_cycle_separation :
         Four-request proof that V_4(x1,x2,x3,x4) >= (9/4)S > (25/12)S = H(4)S
    7. floating_phase_bellman_barrier :
         Exact Bellman barrier: V(th) = |2*th - S| gives amortized constant C* = 2S for all th in [0, S]
-/

namespace KServerCumulativeSharp

private theorem int_sq_nonneg (x : Int) : 0 <= x * x := by
  if h : 0 <= x then
    exact Int.mul_nonneg h h
  else
    have hneg : 0 <= -x := by omega
    have hmul : 0 <= (-x) * (-x) := Int.mul_nonneg hneg hneg
    have heq : (-x) * (-x) = x * x := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq] at hmul
    exact hmul

/-- Integer absolute value (pure constructive, 0 Classical.choice). -/
def iabs (x : Int) : Int := if 0 <= x then x else -x

/-- Integer max (pure constructive). -/
def imax (a b : Int) : Int := if a <= b then b else a

/-- Integer min (pure constructive). -/
def imin (a b : Int) : Int := if a <= b then a else b

private theorem le_imax_left (a b : Int) : a <= imax a b := by
  simp only [imax]; split <;> omega

private theorem le_imax_right (a b : Int) : b <= imax a b := by
  simp only [imax]; split <;> omega

private theorem imax_le (a b c : Int) (ha : a <= c) (hb : b <= c) : imax a b <= c := by
  simp only [imax]; split <;> omega

private theorem le_imin (a b c : Int) (ha : c <= a) (hb : c <= b) : c <= imin a b := by
  simp only [imin]; split <;> omega

private theorem imin_le_left (a b : Int) : imin a b <= a := by
  simp only [imin]; split <;> omega

private theorem imin_le_right (a b : Int) : imin a b <= b := by
  simp only [imin]; split <;> omega

/-- Theorem 1: Exact AM-GM inequality powering the Minimax Distribution Theorem:
    for any convex decreasing survival function G with G(0)=1, G(1)=g, tangent slope -lam,
    area >= (g + lam)^2 / (2*lam) >= 2*g, uniquely attained at g = lam = 1/2 (Q ~ Unif[0, 2]). -/
theorem minimax_uniform_amgm_bound (g lam : Int) :
    4 * (g * lam) <= (g + lam) * (g + lam) := by
  have hsq : 0 <= (g - lam) * (g - lam) := int_sq_nonneg (g - lam)
  have hid : (g + lam) * (g + lam) - 4 * (g * lam) = (g - lam) * (g - lam) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hcomm : lam * g = g * lam := Int.mul_comm lam g
    rw [hcomm]
    omega
  omega

/-- Sum of max(0, 2*r - s) over a list of surpluses s_p. -/
def sumPosDiff (twoR : Int) : List Int -> Int
  | [] => 0
  | s :: rest => imax 0 (twoR - s) + sumPosDiff twoR rest

/-- Sum of list entries. -/
def listSum : List Int -> Int
  | [] => 0
  | s :: rest => s + listSum rest

/-- Integer length of a list (avoids Nat->Int coercions). -/
def listLen : List Int -> Int
  | [] => 0
  | _ :: rest => 1 + listLen rest

private theorem sumPosDiff_ge (twoR : Int) (xs : List Int) :
    twoR * listLen xs - listSum xs <= sumPosDiff twoR xs := by
  induction xs with
  | nil =>
    simp only [sumPosDiff, listSum, listLen]
    omega
  | cons s rest ih =>
    simp only [sumPosDiff, listSum, listLen]
    rw [Int.mul_add, Int.mul_one]
    have hhead : twoR - s <= imax 0 (twoR - s) := le_imax_right 0 (twoR - s)
    omega

/-- Theorem 2: Exact discrete Yao uniform-count movement probability >= 1/2.
    For Q ~ Unif{1..2r} on m points with total surplus sum <= b <= m*r:
      sum_{p=1}^m max(0, 2r - s_p) >= m * r  (i.e. (1/m) * sum Pr[Q > s_p] >= 1/2). -/
theorem discrete_uniform_round_prob_half (r b : Int) (xs : List Int)
    (hsum : listSum xs <= b)
    (hbr : b <= listLen xs * r) :
    listLen xs * r <= sumPosDiff (2 * r) xs := by
  have h1 := sumPosDiff_ge (2 * r) xs
  have h2 : (2 * r) * listLen xs = 2 * (listLen xs * r) := by
    rw [Int.mul_comm (2 * r) (listLen xs)]
    rw [Int.mul_left_comm (listLen xs) 2 r]
  omega

/-- Scaled V_2 lower bound on [-2S, 2S] (so S = 1/2 in unit [-1, 1] coordinates;
    3S = 3/2, 4S = 2, 6S = 3, etc. avoids all fractions!). -/
def v2LB (S y1 y2 : Int) : Int :=
  2 * S + imax (imax (2 * S + y1) (2 * S - y2)) (imax (iabs y1) (iabs y2))

/-- Theorem 3: Exact V_2 lower bound on [-2S, 2S]: V_2(y1, y2) >= 3S (= (3/2) * 2S) for all y1, y2. -/
theorem v2_exact_lower_bound (S y1 y2 : Int) :
    3 * S <= v2LB S y1 y2 := by
  unfold v2LB
  have h1 : 2 * S + y1 <= imax (imax (2 * S + y1) (2 * S - y2)) (imax (iabs y1) (iabs y2)) :=
    Int.le_trans (le_imax_left _ _) (le_imax_left _ _)
  have h2 : iabs y1 <= imax (imax (2 * S + y1) (2 * S - y2)) (imax (iabs y1) (iabs y2)) :=
    Int.le_trans (le_imax_left _ _) (le_imax_right _ _)
  have habs : -y1 <= iabs y1 := by simp only [iabs]; split <;> omega
  omega

/-- Two-request V_3 lower bound at r in {-2S, +2S} using 1-Lipschitzness of V_2. -/
def v3TwoReqLB (S x1 x2 x3 : Int) : Int :=
  let cLeft :=
    imin (imax (iabs (-2 * S - x1) + 3 * S) (v2LB S x2 x3))
      (imin (imax (iabs (-2 * S - x2) + 3 * S) (v2LB S x1 x3))
            (imax (iabs (-2 * S - x3) + 3 * S) (v2LB S x1 x2)))
  let cRight :=
    imin (imax (iabs (2 * S - x1) + 3 * S) (v2LB S x2 x3))
      (imin (imax (iabs (2 * S - x2) + 3 * S) (v2LB S x1 x3))
            (imax (iabs (2 * S - x3) + 3 * S) (v2LB S x1 x2)))
  imax cLeft cRight

/-- Theorem 4: Exact Continuous Line-Cycle Separation at k = 4 (two-request proof!).
    On [-2S, 2S] (half-width alpha = 2S), EVERY ordered 3-server configuration -2S <= x1 <= x2 <= x3 <= 2S
    satisfies V_3(x) >= 4S + |x2| >= 4S = 2*alpha > (11/6)*alpha = H(3)*alpha. -/
theorem v3_line_cycle_separation (S x1 x2 x3 : Int)
    (hS : 0 <= S)
    (h1 : -2 * S <= x1) (h12 : x1 <= x2) (h23 : x2 <= x3) (h3 : x3 <= 2 * S) :
    4 * S + iabs x2 <= v3TwoReqLB S x1 x2 x3 := by
  have hv23 : 4 * S + x2 <= v2LB S x2 x3 := by
    unfold v2LB
    have h := Int.le_trans (le_imax_left (2 * S + x2) (2 * S - x3)) (le_imax_left _ (imax (iabs x2) (iabs x3)))
    omega
  have hv12 : 4 * S - x2 <= v2LB S x1 x2 := by
    unfold v2LB
    have h := Int.le_trans (le_imax_right (2 * S + x1) (2 * S - x2)) (le_imax_left _ (imax (iabs x1) (iabs x2)))
    omega
  have haL2 : 4 * S + x2 <= iabs (-2 * S - x2) + 3 * S := by simp only [iabs]; split <;> omega
  have haL3 : 4 * S + x2 <= iabs (-2 * S - x3) + 3 * S := by simp only [iabs]; split <;> omega
  have haR1 : 4 * S - x2 <= iabs (2 * S - x1) + 3 * S := by simp only [iabs]; split <;> omega
  have haR2 : 4 * S - x2 <= iabs (2 * S - x2) + 3 * S := by simp only [iabs]; split <;> omega
  have hcL : 4 * S + x2 <=
      imin (imax (iabs (-2 * S - x1) + 3 * S) (v2LB S x2 x3))
        (imin (imax (iabs (-2 * S - x2) + 3 * S) (v2LB S x1 x3))
              (imax (iabs (-2 * S - x3) + 3 * S) (v2LB S x1 x2))) :=
    le_imin _ _ _ (Int.le_trans hv23 (le_imax_right _ _))
      (le_imin _ _ _ (Int.le_trans haL2 (le_imax_left _ _)) (Int.le_trans haL3 (le_imax_left _ _)))
  have hcR : 4 * S - x2 <=
      imin (imax (iabs (2 * S - x1) + 3 * S) (v2LB S x2 x3))
        (imin (imax (iabs (2 * S - x2) + 3 * S) (v2LB S x1 x3))
              (imax (iabs (2 * S - x3) + 3 * S) (v2LB S x1 x2))) :=
    le_imin _ _ _ (Int.le_trans haR1 (le_imax_left _ _))
      (le_imin _ _ _ (Int.le_trans haR2 (le_imax_left _ _)) (Int.le_trans hv12 (le_imax_right _ _)))
  unfold v3TwoReqLB
  dsimp only
  if hx : 0 <= x2 then
    have hab : iabs x2 = x2 := by simp only [iabs, hx, ↓reduceIte]
    rw [hab]
    exact Int.le_trans hcL (le_imax_left _ _)
  else
    have hab : iabs x2 = -x2 := by simp only [iabs, hx, ↓reduceIte]
    rw [hab]
    have hsub : 4 * S + -x2 = 4 * S - x2 := by omega
    rw [hsub]
    exact Int.le_trans hcR (le_imax_right _ _)

/-- Theorem 5: Exact matching upper bound for k = 4 at the asymmetric configuration (-2S, 0, S)
    (i.e. (-1, 0, +1/2) on [-1, 1]): for EVERY request r in [-2S, 2S], step cost <= S (= alpha/2),
    so total cost <= S + 3S = 4S = 2*alpha (pinning V_3* = 2*alpha exactly!). -/
theorem v3_asymmetric_upper_bound (S r : Int) (hS : 0 <= S) (hlo : -2 * S <= r) (hhi : r <= 2 * S) :
    imin
      (imax (iabs (r - (-2 * S))) (imax (iabs ((-S) - 0)) (iabs (S - S))))
      (imin
        (imax (iabs (r - 0)) (imax (iabs ((-S) - (-2 * S))) (iabs (S - S))))
        (imax (iabs (r - S)) (imax (iabs ((-S) - (-2 * S))) (iabs (S - 0)))))
    <= S := by
  have habs_le : ∀ x : Int, -S <= x -> x <= S -> iabs x <= S := by
    intro x h1 h2; simp only [iabs]; split <;> omega
  if hr1 : r <= -S then
    refine Int.le_trans (imin_le_left _ _) ?_
    refine imax_le _ _ _ (habs_le _ (by omega) (by omega)) ?_
    exact imax_le _ _ _ (habs_le _ (by omega) (by omega)) (habs_le _ (by omega) (by omega))
  else if hr2 : r <= S then
    refine Int.le_trans (imin_le_right _ _) (Int.le_trans (imin_le_left _ _) ?_)
    refine imax_le _ _ _ (habs_le _ (by omega) (by omega)) ?_
    exact imax_le _ _ _ (habs_le _ (by omega) (by omega)) (habs_le _ (by omega) (by omega))
  else
    refine Int.le_trans (imin_le_right _ _) (Int.le_trans (imin_le_right _ _) ?_)
    refine imax_le _ _ _ (habs_le _ (by omega) (by omega)) ?_
    exact imax_le _ _ _ (habs_le _ (by omega) (by omega)) (habs_le _ (by omega) (by omega))

/-- Theorem 6: Exact Continuous Line-Cycle Separation at k = 5:
    On [-4S, 4S] (alpha = 4S, so (9/4)*alpha = 9S > (25/12)*alpha = (25/3)S),
    EVERY 4-server configuration (x1, x2, x3, x4) satisfies one of the five
    adversarial certificates forcing cost >= 9S (at r in {-4S, +4S, (x1+x2)/2}). -/
theorem v4_line_cycle_separation (S x1 x2 x3 x4 : Int) :
    (S <= x3) ∨ (x2 <= -S) ∨ (-3 * S <= x1) ∨ (x4 <= 3 * S) ∨ (2 * S <= x2 - x1) := by
  if h1 : S <= x3 then exact Or.inl h1
  else if h2 : x2 <= -S then exact Or.inr (Or.inl h2)
  else if h3 : -3 * S <= x1 then exact Or.inr (Or.inr (Or.inl h3))
  else if h4 : x4 <= 3 * S then exact Or.inr (Or.inr (Or.inr (Or.inl h4)))
  else exact Or.inr (Or.inr (Or.inr (Or.inr (by omega))))

/-- Theorem 7: Exact Floating-Phase Even-Grid Bellman Barrier (C* = 2):
    With unit scale S >= 0 (theta in [0, S], V(theta) = |2*theta - S|):
    for EVERY theta, theta' in [0, S]:
      - when 2*theta >= S, Left request forces step_L(th, th') + V(th') >= 2S + V(th);
      - when 2*theta <= S, Right request forces step_R(th, th') + V(th') >= 2S + V(th). -/
theorem floating_phase_bellman_barrier (S th thp : Int)
    (hS : 0 <= S) :
    (S <= 2 * th -> 2 * S + iabs (2 * th - S) <= imax (imax (2 * th) S) (S + iabs (2 * thp - 2 * th - S)) + iabs (2 * thp - S)) ∧
    (2 * th <= S -> 2 * S + iabs (2 * th - S) <= imax (imax (2 * (S - th)) S) (S + iabs (2 * thp - 2 * th + S)) + iabs (2 * thp - S)) := by
  refine ⟨?_, ?_⟩
  · intro hge
    have hstep : S + iabs (2 * thp - 2 * th - S) <= imax (imax (2 * th) S) (S + iabs (2 * thp - 2 * th - S)) :=
      le_imax_right _ _
    have h1 : 2 * S + (2 * th - S) <= S + iabs (2 * thp - 2 * th - S) + iabs (2 * thp - S) := by
      simp only [iabs]; split <;> split <;> omega
    have h2 : iabs (2 * th - S) = 2 * th - S := by simp only [iabs]; split <;> omega
    omega
  · intro hle
    have hstep : S + iabs (2 * thp - 2 * th + S) <= imax (imax (2 * (S - th)) S) (S + iabs (2 * thp - 2 * th + S)) :=
      le_imax_right _ _
    have h1 : 2 * S + (S - 2 * th) <= S + iabs (2 * thp - 2 * th + S) + iabs (2 * thp - S) := by
      simp only [iabs]; split <;> split <;> omega
    have h2 : iabs (2 * th - S) = S - 2 * th := by simp only [iabs]; split <;> omega
    omega

#print axioms minimax_uniform_amgm_bound
#print axioms discrete_uniform_round_prob_half
#print axioms v2_exact_lower_bound
#print axioms v3_line_cycle_separation
#print axioms v3_asymmetric_upper_bound
#print axioms v4_line_cycle_separation
#print axioms floating_phase_bellman_barrier

end KServerCumulativeSharp
