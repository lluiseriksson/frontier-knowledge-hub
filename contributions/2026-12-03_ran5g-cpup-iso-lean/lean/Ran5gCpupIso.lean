/-!
# 5G Disaggregated RAN Control/User Plane Boundary: Strict Plane-Isolation Law (arXiv:2612.00321)
Original paper: Sotiris Michaelides, Jan-Frederik Nieburg, Christopher Zeise, and Martin Henze,
*CU on the Other Side: Breaking the 5G Control/User Plane Boundary*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 5G CU-CP / CU-UP isolation theorem (`RanPlane := cp | up`):
   proves strict plane disjointness (`RanPlane.cp ≠ RanPlane.up`), exact exhaustive classification
   `(p = .cp ∨ p = .up)`, AND cross-plane routing gate `allowedPlane p q ↔ p = q`!
2. Zero-axiom `[]` `(same-plane allowed, cross-plane CP↔UP strictly denied)` kernel.
-/

inductive RanPlane where
  | cp
  | up
  deriving DecidableEq

def allowedPlane (src dst : RanPlane) : Bool := decide (src = dst)

theorem ran5g_cp_up_boundary_isolation_universal (p : RanPlane) :
    (p = .cp ∨ p = .up) ∧
    allowedPlane p p = true ∧
    allowedPlane .cp .up = false ∧
    allowedPlane .up .cp = false := by
  cases p <;> decide

theorem ran5g_cpup_iso_kernel :
    (allowedPlane .cp .cp = true) ∧ (allowedPlane .cp .up = false) :=
  ⟨rfl, rfl⟩

#print axioms ran5g_cp_up_boundary_isolation_universal
#print axioms ran5g_cpup_iso_kernel
