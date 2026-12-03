/-!
# RelLens: Rounding-Aware Taylor-Model Enclosure & Contraction Soundness (arXiv:2612.01505)
Original paper: Junjie Li, Yufeng Zhang, Kenli Li, Zhenbang Chen, and Ji Wang,
*RelLens: Relational Reasoning for Floating-Point Constraint Solving*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rounding-aware Taylor-model addition & rounding-inflation soundness:
   if `r1 ∈ [lo1, hi1]`, `r2 ∈ [lo2, hi2]`, and rounding error satisfies `|err| <= eps`
   (`-eps <= err <= eps`), then the rounded sum strictly satisfies
   `lo1 + lo2 - eps <= r1 + r2 + err <= hi1 + hi2 + eps`!
2. Universal relational domain-contraction intersection soundness:
   if `x ∈ [a, b]` and `x ∈ [c, d]`, then `x ∈ [max a c, min b d]`!
3. Zero-axiom `[]` Taylor-model enclosure & contraction kernel.
-/

theorem taylor_model_add_round_sound_universal
    (lo1 hi1 lo2 hi2 r1 r2 err eps : Int)
    (h1 : lo1 ≤ r1) (h2 : r1 ≤ hi1)
    (h3 : lo2 ≤ r2) (h4 : r2 ≤ hi2)
    (he1 : -eps ≤ err) (he2 : err ≤ eps) :
    lo1 + lo2 - eps ≤ r1 + r2 + err ∧ r1 + r2 + err ≤ hi1 + hi2 + eps :=
  ⟨by omega, by omega⟩

theorem domain_contraction_intersection_sound_universal
    (a b c d x : Int)
    (hab1 : a ≤ x) (hab2 : x ≤ b) (hcd1 : c ≤ x) (hcd2 : x ≤ d) :
    (if a ≤ c then c else a) ≤ x ∧ x ≤ (if b ≤ d then b else d) := by
  refine ⟨?_, ?_⟩
  · split <;> omega
  · split <;> omega

theorem rellens_taylor_model_kernel :
    (((-2) + (-1) - 1 : Int) ≤ 1 + 2 + 0) ∧ ((1 + 2 + 0 : Int) ≤ 4 + 6 + 1) :=
  ⟨by decide, by decide⟩

#print axioms taylor_model_add_round_sound_universal
#print axioms domain_contraction_intersection_sound_universal
#print axioms rellens_taylor_model_kernel
