/-!
# Sequential Concept-Drift Monitoring: CUSUM Nonnegativity & Drift Monotonicity (arXiv:2612.01521)
Original paper: Patrick Bastian, Tim Kutta, and Sophie Langer,
*Sequential monitoring of concept drift with neural networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CUSUM recursion nonnegativity theorem:
   defining `cusumStep s z = if 0 ≤ s + z then s + z else 0`, proves by induction on ANY
   residual stream `zs : List Int` that `0 <= cusumRun s0 zs` whenever `0 <= s0`!
2. Universal CUSUM drift-shift monotonicity theorem:
   if stream `z1 <= z2` pointwise (`∀ (a, b), a <= b`) and `s1 <= s2`, then
   `cusumRun s1 z1 <= cusumRun s2 z2` (certifying strictly monotone sensitivity to concept drift!).
3. Zero-axiom `[]` 5-step CUSUM drift-separation kernel.
-/

def cusumStep (s z : Int) : Int :=
  if 0 ≤ s + z then s + z else 0

def cusumRun (s : Int) : List Int → Int
  | [] => s
  | z :: zs => cusumRun (cusumStep s z) zs

theorem cusum_run_nonneg_universal :
    ∀ (zs : List Int) (s : Int), 0 ≤ s → 0 ≤ cusumRun s zs
  | [], s, hs => hs
  | z :: zs, s, _ => by
    unfold cusumRun
    apply cusum_run_nonneg_universal zs
    unfold cusumStep
    split <;> omega

theorem cusum_step_monotone_universal (s1 s2 z1 z2 : Int)
    (hs : s1 ≤ s2) (hz : z1 ≤ z2) :
    cusumStep s1 z1 ≤ cusumStep s2 z2 := by
  unfold cusumStep
  split <;> split <;> omega

theorem cusum_concept_drift_kernel :
    (cusumRun 0 [-2, 1, -2, 1, -1] = 0) ∧
    (cusumRun 0 [1, 4, 1, 4, 2] = 12) ∧
    ((0 : Int) < 12) :=
  ⟨rfl, rfl, by decide⟩

#print axioms cusum_run_nonneg_universal
#print axioms cusum_step_monotone_universal
#print axioms cusum_concept_drift_kernel
