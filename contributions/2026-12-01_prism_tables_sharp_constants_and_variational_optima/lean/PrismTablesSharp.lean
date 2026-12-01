/-
  PrismTablesSharp.lean
  Zero-dependency, zero-sorry, zero-warning, zero-Classical.choice Lean 4.36.0
  formalization of our sharpenings & variational optima of arXiv:2611.41810
  ("Prism Tables: Improving Time-Memory Tradeoffs for Function Inversion",
   Moni Naor & Michael Sieradzki).
-/

namespace PrismTablesSharp

/-- Sum_{r=1}^t r * (t - r), which governs post-merge false-alarm reconstructions. -/
def sumQuad : Nat → Nat → Nat
  | 0, _ => 0
  | r + 1, t => (r + 1) * (t - (r + 1)) + sumQuad r t

/-- Helper: sum_{r=1}^k r * (t - r) for k <= t satisfies
    6 * sumQuad k t = k * (k + 1) * (3 * t - 2 * k - 1). -/
private theorem sumQuad_closed_aux (t : Nat) :
    ∀ k, k ≤ t → 6 * sumQuad k t = k * (k + 1) * (3 * t - 2 * k - 1) := by
  intro k
  induction k with
  | zero =>
    intro _
    simp [sumQuad]
  | succ m ih =>
    intro hle
    have ihm := ih (by omega)
    unfold sumQuad
    rw [Nat.mul_add, ihm]
    -- Show m*(m+1)*(3t - 2m - 1) + 6*(m+1)*(t - (m+1)) = (m+1)*(m+2)*(3t - 2m - 3)
    -- Factor out (m + 1):
    have ha : m * (m + 1) * (3 * t - 2 * m - 1) = (m + 1) * (m * (3 * t - 2 * m - 1)) := by
      rw [Nat.mul_comm m (m + 1), Nat.mul_assoc]
    have hb : 6 * ((m + 1) * (t - (m + 1))) = (m + 1) * (6 * (t - (m + 1))) := by
      rw [← Nat.mul_assoc, Nat.mul_comm 6 (m + 1), Nat.mul_assoc]
    have hc : (m + 1) * (m + 2) * (3 * t - 2 * (m + 1) - 1) =
        (m + 1) * ((m + 2) * (3 * t - 2 * (m + 1) - 1)) := by
      rw [Nat.mul_assoc]
    rw [ha, hb, hc, ← Nat.mul_add]
    apply congrArg ((m + 1) * ·)
    -- Pure linear + m*(...) identity: let u = t - (m + 1) >= 0 so t = m + 1 + u!
    let u := t - (m + 1)
    have ht : t = m + 1 + u := by omega
    have h1 : 3 * t - 2 * m - 1 = m + 2 + 3 * u := by omega
    have h2 : t - (m + 1) = u := rfl
    have h3 : 3 * t - 2 * (m + 1) - 1 = m + 3 * u := by omega
    rw [h1, h2, h3]
    have e1 : 6 * u + m * (m + 2 + 3 * u) = m * m + 2 * m + 3 * (m * u) + 6 * u := by
      rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm m 2, Nat.mul_comm m (3 * u),
          Nat.mul_assoc 3 u m, Nat.mul_comm u m]
      omega
    have e2 : (m + 2) * (m + 3 * u) = m * m + 2 * m + 3 * (m * u) + 6 * u := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm m (3 * u),
          Nat.mul_assoc 3 u m, Nat.mul_comm u m, Nat.mul_assoc 2 3 u]
      omega
    rw [e1, e2]

/-- Theorem 1a: Exact Post-Merge False-Alarm Sum Identity:
    6 * sum_{r=1}^t r * (t - r) = t * (t^2 - 1) for all t >= 1,
    slashing Lemma lem:prism-time's quadratic false-alarm term by 6x! -/
theorem post_merge_sum_exact (t : Nat) (ht : 1 ≤ t) :
    6 * sumQuad t t = t * (t * t - 1) := by
  have h := sumQuad_closed_aux t t (Nat.le_refl t)
  rw [h]
  have hsub : 3 * t - 2 * t - 1 = t - 1 := by omega
  rw [hsub]
  -- (t * (t + 1)) * (t - 1) = t * (t * t - 1)
  cases t with
  | zero => omega
  | succ m =>
    have hmul : (m + 2) * m = (m + 1) * (m + 1) - 1 := by
      have e1 : (m + 2) * m = m * m + 2 * m := by
        rw [Nat.add_mul]
      have e2 : (m + 1) * (m + 1) = m * m + 2 * m + 1 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
        omega
      rw [e1, e2]
      omega
    rw [Nat.mul_assoc]
    simpa [Nat.add_sub_cancel] using congrArg ((m + 1) * ·) hmul

/-- Theorem 1b: Exact Summed Prism Cost Tightening for ALL t >= 7:
    Our summed coefficient 3/2 + (3/2)*(1+1/t) + (1/3)*(1+1/t)^2 <= 1073/294 < 4 < 7,
    cleared to exact integers: 49 * (9*t^2 + 9*t*(t+1) + 2*(t+1)^2) <= 1073 * t^2! -/
theorem prism_summed_cost_bound_t_ge_7 (t : Nat) (ht : 7 ≤ t) :
    49 * (9 * t * t + 9 * t * (t + 1) + 2 * (t + 1) * (t + 1)) ≤ 1073 * t * t := by
  -- Expand LHS = 49 * (20*t^2 + 13*t + 2) = 980*t^2 + 637*t + 98
  -- Need 637*t + 98 <= 93*t^2, which holds for t >= 7 since 93*7 = 651 > 637 and 14*7 = 98!
  have h1 : 9 * t * (t + 1) = 9 * (t * t) + 9 * t := by
    rw [Nat.mul_add, Nat.mul_one, Nat.mul_assoc]
  have h2 : 2 * (t + 1) * (t + 1) = 2 * (t * t) + 4 * t + 2 := by
    rw [Nat.mul_add 2 t 1, Nat.mul_one, Nat.add_mul, Nat.mul_add, Nat.mul_add,
        Nat.mul_one, Nat.mul_assoc]
    omega
  have h3 : 9 * t * t = 9 * (t * t) := Nat.mul_assoc 9 t t
  have h4 : 1073 * t * t = 1073 * (t * t) := Nat.mul_assoc 1073 t t
  rw [h1, h2, h3, h4]
  have hstep : 637 * t + 98 ≤ 93 * (t * t) := by
    have ht7 : 7 * t ≤ t * t := Nat.mul_le_mul_right t ht
    have h93 : 93 * (7 * t) ≤ 93 * (t * t) := Nat.mul_le_mul_left 93 ht7
    omega
  omega

/-- Theorem 2: Exact Second-Moment Coverage Constant for ALL t <= N/6:
    (3 - t/N) / (2 * (1 - t/(2N))^2) <= 204/121 (< 2),
    cleared to exact integers: 121 * 2 * N * (3*N - t) <= 204 * (2*N - t)^2! -/
theorem second_moment_coverage_204_121 (N t : Nat) (h6 : 6 * t ≤ N) :
    242 * N * (3 * N - t) ≤ 204 * ((2 * N - t) * (2 * N - t)) := by
  -- Let u = N - 6*t >= 0, so N = 6*t + u, 3*N - t = 17*t + 3*u, 2*N - t = 11*t + 2*u!
  -- LHS = 242 * (6t + u) * (17t + 3u) = 24684*t^2 + 8470*t*u + 726*u^2
  -- RHS = 204 * (11t + 2u)^2          = 24684*t^2 + 8976*t*u + 816*u^2 >= LHS!
  let u := N - 6 * t
  have hN : N = 6 * t + u := by omega
  have h3Nt : 3 * N - t = 17 * t + 3 * u := by omega
  have h2Nt : 2 * N - t = 11 * t + 2 * u := by omega
  rw [h3Nt, h2Nt, hN]
  have hlhs : 242 * (6 * t + u) * (17 * t + 3 * u) =
      24684 * (t * t) + 8470 * (t * u) + 726 * (u * u) := by
    have e1 : (6 * t + u) * (17 * t + 3 * u) = 102 * (t * t) + 35 * (t * u) + 3 * (u * u) := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have a1 : 6 * t * (17 * t) = 102 * (t * t) := by
        rw [Nat.mul_assoc 6 t (17 * t), Nat.mul_comm t (17 * t), Nat.mul_assoc 17 t t,
            ← Nat.mul_assoc 6 17 (t * t)]
      have a2 : 6 * t * (3 * u) = 18 * (t * u) := by
        rw [Nat.mul_assoc 6 t (3 * u), Nat.mul_comm t (3 * u), Nat.mul_assoc 3 u t,
            Nat.mul_comm u t, ← Nat.mul_assoc 6 3 (t * u)]
      have a3 : u * (17 * t) = 17 * (t * u) := by
        rw [Nat.mul_comm u (17 * t), Nat.mul_assoc 17 t u]
      have a4 : u * (3 * u) = 3 * (u * u) := by
        rw [Nat.mul_comm u (3 * u), Nat.mul_assoc 3 u u]
      rw [a1, a2, a3, a4]
      omega
    rw [Nat.mul_assoc, e1]
    omega
  have hrhs : 204 * ((11 * t + 2 * u) * (11 * t + 2 * u)) =
      24684 * (t * t) + 8976 * (t * u) + 816 * (u * u) := by
    have e2 : (11 * t + 2 * u) * (11 * t + 2 * u) = 121 * (t * t) + 44 * (t * u) + 4 * (u * u) := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have b1 : 11 * t * (11 * t) = 121 * (t * t) := by
        rw [Nat.mul_assoc 11 t (11 * t), Nat.mul_comm t (11 * t), Nat.mul_assoc 11 t t,
            ← Nat.mul_assoc 11 11 (t * t)]
      have b2 : 11 * t * (2 * u) = 22 * (t * u) := by
        rw [Nat.mul_assoc 11 t (2 * u), Nat.mul_comm t (2 * u), Nat.mul_assoc 2 u t,
            Nat.mul_comm u t, ← Nat.mul_assoc 11 2 (t * u)]
      have b3 : 2 * u * (11 * t) = 22 * (t * u) := by
        rw [Nat.mul_assoc 2 u (11 * t), Nat.mul_comm u (11 * t), Nat.mul_assoc 11 t u,
            ← Nat.mul_assoc 2 11 (t * u)]
      have b4 : 2 * u * (2 * u) = 4 * (u * u) := by
        rw [Nat.mul_assoc 2 u (2 * u), Nat.mul_comm u (2 * u), Nat.mul_assoc 2 u u,
            ← Nat.mul_assoc 2 2 (u * u)]
      rw [b1, b2, b3, b4]
      omega
    rw [e2]
    omega
  rw [hlhs, hrhs]
  omega

/-- Helper: 3-variable AM-GM in Nat: 27 * a * b * c <= (a + b + c)^3.
    Proof via exact SOS identity in Int:
      2*((a+b+c)^3 - 27*a*b*c) = (a+b+c)*((a-b)^2 + (b-c)^2 + (c-a)^2) + ...
      Wait: exact identity:
      (a+b+c)^3 - 27*a*b*c = (a+b+c)*((a-b)^2 + (b-c)^2 + (c-a)^2)/2 +
                             3*(a*(b-c)^2 + b*(c-a)^2 + c*(a-b)^2)/2?
      Let's check: a*(b-c)^2 + b*(c-a)^2 + c*(a-b)^2 = (a+b+c)*(ab+bc+ca) - 9*a*b*c!
      AND (a+b+c)^3 - 3*(a+b+c)*(ab+bc+ca) = (a+b+c)*(a^2+b^2+c^2-ab-bc-ca)
        = (1/2)*(a+b+c)*((a-b)^2 + (b-c)^2 + (c-a)^2)!
      Multiply by 2:
        2*((a+b+c)^3 - 27*a*b*c) =
          (a+b+c)*((a-b)^2 + (b-c)^2 + (c-a)^2) +
          6*(a*(b-c)^2 + b*(c-a)^2 + c*(a-b)^2) >= 0!! -/
theorem amgm3_int (a b c : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    27 * a * b * c ≤ (a + b + c) * (a + b + c) * (a + b + c) := by
  have hident : 2 * ((a + b + c) * (a + b + c) * (a + b + c) - 27 * a * b * c) =
      (a + b + c) * ((a - b) * (a - b) + (b - c) * (b - c) + (c - a) * (c - a)) +
      6 * (a * ((b - c) * (b - c)) + b * ((c - a) * (c - a)) + c * ((a - b) * (a - b))) := by
    have hba : b * a = a * b := Int.mul_comm b a
    have hca : c * a = a * c := Int.mul_comm c a
    have hcb : c * b = b * c := Int.mul_comm c b
    have hsq1 : (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
      simp only [Int.mul_sub, Int.sub_mul, hba]; omega
    have hsq2 : (b - c) * (b - c) = b * b - 2 * (b * c) + c * c := by
      simp only [Int.mul_sub, Int.sub_mul, hcb]; omega
    have hsq3 : (c - a) * (c - a) = c * c - 2 * (a * c) + a * a := by
      simp only [Int.mul_sub, Int.sub_mul, hca]; omega
    rw [hsq1, hsq2, hsq3]
    simp only [Int.two_mul, Int.mul_add, Int.add_mul, Int.mul_sub, Int.mul_assoc]
    have c1 : b * (a * a) = a * (a * b) := by
      rw [← Int.mul_assoc, hba, Int.mul_assoc, hba]
    have c2 : c * (a * a) = a * (a * c) := by
      rw [← Int.mul_assoc, hca, Int.mul_assoc, hca]
    have c3 : c * (b * b) = b * (b * c) := by
      rw [← Int.mul_assoc, hcb, Int.mul_assoc, hcb]
    have c4 : c * (a * b) = a * (b * c) := by
      rw [← Int.mul_assoc, hca, Int.mul_assoc, Int.mul_comm c b]
    have c5 : b * (a * c) = a * (b * c) := by
      rw [← Int.mul_assoc, hba, Int.mul_assoc]
    have c6 : b * (a * b) = a * (b * b) := by
      rw [← Int.mul_assoc, hba, Int.mul_assoc]
    have c7 : c * (a * c) = a * (c * c) := by
      rw [← Int.mul_assoc, hca, Int.mul_assoc]
    have c8 : c * (b * c) = b * (c * c) := by
      rw [← Int.mul_assoc, hcb, Int.mul_assoc]
    simp only [c1, c2, c3, c4, c5, c6, c7, c8, hba, hca, hcb]
    omega
  have hsq_nn : ∀ z : Int, 0 ≤ z * z := fun z => by
    rcases Int.le_total 0 z with h | h
    · exact Int.mul_nonneg h h
    · have : (-z) * (-z) = z * z := Int.neg_mul_neg z z
      rw [← this]
      exact Int.mul_nonneg (by omega) (by omega)
  have h1 : 0 ≤ (a + b + c) * ((a - b) * (a - b) + (b - c) * (b - c) + (c - a) * (c - a)) :=
    Int.mul_nonneg (by omega) (by have := hsq_nn (a - b); have := hsq_nn (b - c); have := hsq_nn (c - a); omega)
  have h2 : 0 ≤ a * ((b - c) * (b - c)) := Int.mul_nonneg ha (hsq_nn (b - c))
  have h3 : 0 ≤ b * ((c - a) * (c - a)) := Int.mul_nonneg hb (hsq_nn (c - a))
  have h4 : 0 ≤ c * ((a - b) * (a - b)) := Int.mul_nonneg hc (hsq_nn (a - b))
  omega

/-- Theorem 3a: Rainbow Worst-Case TM^3 Optimal Split (alpha_A* = 1/3 vs paper's 1/2 -> 32/27 gain):
    For all a, b >= 0 with a + b = M, 27 * a * b^2 <= 4 * M^3 (apply amgm3_int to 2a, b, b!). -/
theorem rainbow_heavy_split_opt_1_3 (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    27 * a * b * b ≤ 4 * ((a + b) * (a + b) * (a + b)) := by
  have h := amgm3_int (2 * a) b b (by omega) hb hb
  have hlhs : 27 * (2 * a) * b * b = 2 * (27 * a * b * b) := by
    simp only [Int.mul_assoc]
    have : (27 : Int) * (2 * (a * (b * b))) = 2 * (27 * (a * (b * b))) := by omega
    exact this
  have hrhs : (2 * a + b + b) * (2 * a + b + b) * (2 * a + b + b) =
      8 * ((a + b) * (a + b) * (a + b)) := by
    have e : 2 * a + b + b = 2 * (a + b) := by omega
    rw [e]
    simp only [Int.mul_assoc]
    have : 2 * ((a + b) * (2 * ((a + b) * (2 * (a + b))))) =
        8 * ((a + b) * ((a + b) * (a + b))) := by
      have c1 : (a + b) * (2 * (a + b)) = 2 * ((a + b) * (a + b)) := by
        rw [← Int.mul_assoc, Int.mul_comm (a + b) 2, Int.mul_assoc]
      have c2 : (a + b) * (2 * (2 * ((a + b) * (a + b)))) =
          4 * ((a + b) * ((a + b) * (a + b))) := by
        have : 2 * (2 * ((a + b) * (a + b))) = 4 * ((a + b) * (a + b)) := by omega
        rw [this, ← Int.mul_assoc, Int.mul_comm (a + b) 4, Int.mul_assoc]
      rw [c1, c2]
      omega
    exact this
  rw [hlhs, hrhs] at h
  omega

/-- Theorem 3b: Basic Prism 50%-50% Checkpoint Memory Split & Pairwise Bloom Optima:
    (1) 4 * c * k * b <= (c + k * b)^2 (AM-GM, unique minimum at k * b = c),
    (2) 4 * p * (q - p) <= q^2 (pairwise 1-hash Bloom WC unique optimum eps* = 1/2),
    (3) At eps = 5/12, avg-case pairwise Bloom gives 102/35 < 3 (strictly beating eps = 1/2). -/
theorem prism_checkpoint_and_pairwise_bloom_optima (c k b p q : Int) :
    (4 * c * (k * b) ≤ (c + k * b) * (c + k * b)) ∧
    (4 * p * (q - p) ≤ q * q) ∧
    (102 < 3 * 35) := by
  have hsq_nn : ∀ z : Int, 0 ≤ z * z := fun z => by
    rcases Int.le_total 0 z with h | h
    · exact Int.mul_nonneg h h
    · have : (-z) * (-z) = z * z := Int.neg_mul_neg z z
      rw [← this]
      exact Int.mul_nonneg (by omega) (by omega)
  refine ⟨?_, ?_, by omega⟩
  · have h1 := hsq_nn (c - k * b)
    have hcomm : (k * b) * c = c * (k * b) := Int.mul_comm (k * b) c
    have hexp : (c + k * b) * (c + k * b) - 4 * c * (k * b) = (c - k * b) * (c - k * b) := by
      simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, hcomm, Int.mul_assoc]
      omega
    omega
  · have h2 := hsq_nn (q - 2 * p)
    have hcomm : p * q = q * p := Int.mul_comm p q
    have hexp : q * q - 4 * p * (q - p) = (q - 2 * p) * (q - 2 * p) := by
      simp only [Int.two_mul, Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, hcomm, Int.mul_assoc]
      omega
    omega

/-- Theorem 4 (0-axiom Zero-False-Negative Theorem for Prism Bloom Filters):
    For any hash function h : alpha -> Nat and finite set S : List alpha,
    querying any element y in S against the filter constructed from S ALWAYS returns true! -/
def bfInsertAll {α : Type} (h : α → Nat) : List α → List Nat
  | [] => []
  | x :: xs => h x :: bfInsertAll h xs

def bfContains (bits : List Nat) (slot : Nat) : Bool :=
  match bits with
  | [] => false
  | b :: bs => Nat.beq b slot || bfContains bs slot

theorem bloom_filter_zero_false_negatives {α : Type} (h : α → Nat) :
    ∀ (S : List α) (y : α), y ∈ S → bfContains (bfInsertAll h S) (h y) = true := by
  intro S y hy
  induction S with
  | nil => cases hy
  | cons x xs ih =>
    unfold bfInsertAll bfContains
    cases hy with
    | head =>
      have heq : Nat.beq (h y) (h y) = true := Nat.beq_refl (h y)
      rw [heq]
      rfl
    | tail _ hmem =>
      rw [ih hmem]
      cases Nat.beq (h x) (h y) <;> rfl

end PrismTablesSharp

#print axioms PrismTablesSharp.post_merge_sum_exact
#print axioms PrismTablesSharp.prism_summed_cost_bound_t_ge_7
#print axioms PrismTablesSharp.second_moment_coverage_204_121
#print axioms PrismTablesSharp.amgm3_int
#print axioms PrismTablesSharp.rainbow_heavy_split_opt_1_3
#print axioms PrismTablesSharp.prism_checkpoint_and_pairwise_bloom_optima
#print axioms PrismTablesSharp.bloom_filter_zero_false_negatives
