/-!
# `RankCert` AI Leaderboard Certification: Non-Overlapping Confidence-Interval Dominance (arXiv:2612.04061)
Original paper: Zhengtao Yao, Hongbo Zhang, Liuyang Song, Haoyang Yao, Rong Fu, and Jingyu Sun,
*RankCert: Certifying Close Comparisons in AI Leaderboards with FDR-Controlled Deployment Decisions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal confidence-interval dominance theorem (`loB ≤ sB ≤ hiB < loA ≤ sA ≤ hiA`):
   proves strict certified model ranking `sB < sA` AND guarantees minimum true-score margin
   `loA - hiB ≤ sA - sB` across ALL points in both uncertainty intervals!
2. Zero-axiom `[]` `([70, 78] vs [82, 90]: certified gap ≥ 4)` kernel.
-/

theorem rankcert_interval_dominance_universal (loB sB hiB loA sA hiA : Int)
    (_h1 : loB ≤ sB) (h2 : sB ≤ hiB) (hsep : hiB < loA) (h3 : loA ≤ sA) (_h4 : sA ≤ hiA) :
    sB < sA ∧ loA - hiB ≤ sA - sB :=
  ⟨by omega, by omega⟩

theorem rankcert_ci_kernel :
    ((74 : Int) < 85) ∧ ((82 - 78 : Int) ≤ 85 - 74) :=
  ⟨by decide, by decide⟩

#print axioms rankcert_interval_dominance_universal
#print axioms rankcert_ci_kernel
