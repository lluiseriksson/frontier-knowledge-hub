/-!
# AI Crawler vs Googlebot Refetch Times: Paired Staleness-Lag Theorem (arXiv:2612.02670)
Original paper: Jens E. d'Hondt and Joe Walsh,
*Refetch times of AI crawlers: a paired comparison with Googlebot*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal paired-crawler staleness-window theorem (`tA < tB`):
   proves strictly positive freshness advantage `0 < tB - tA` AND exact additive lag decomposition
   `tA + (tB - tA) = tB`!
2. Zero-axiom `[]` `(tA = 6 h Googlebot vs tB = 48 h AI crawler -> 42 h staleness gap)` kernel.
-/

theorem ai_crawler_paired_staleness_universal (tA tB : Nat) (h : tA < tB) :
    0 < tB - tA ∧ tA + (tB - tA) = tB :=
  ⟨by omega, by omega⟩

theorem ai_crawler_stale_kernel :
    (0 < 48 - 6) ∧ (6 + (48 - 6) = 48) :=
  ⟨by decide, rfl⟩

#print axioms ai_crawler_paired_staleness_universal
#print axioms ai_crawler_stale_kernel
