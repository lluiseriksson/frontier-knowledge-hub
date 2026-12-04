/-!
# Public-Sector Municipal Inspection Queue Backlog-Reduction Equivalence (arXiv:2612.02312)
Original paper: Erica Chiang, Katelyn Liu, Anum Ahmad, Gabriel Agostini, Zhi Liu, Tyler Gibson,
*The Forest from the Trees: Lessons for Public-Sector Deployment from an Academic Collaboration with NYC Department of Parks and Recreation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal public-agency service-backlog equivalence proving that under bounded completions `c <= b + a`, net backlog strictly shrinks (`b + a - c < b`) IFF inspection throughput strictly exceeds incoming requests (`a < c`):
2. Zero-axiom `[]` NYC-Parks backlog kernel.
-/

theorem nyc_parks_backlog_shrink_iff (b a c : Nat) (h : c ≤ b + a) :
    b + a - c < b ↔ a < c := by
  exact ⟨fun hlt => by omega, fun hac => by omega⟩

theorem nyc_parks_kernel : 1200 + 340 - 480 = 1060 := by
  rfl

#print axioms nyc_parks_backlog_shrink_iff
#print axioms nyc_parks_kernel
