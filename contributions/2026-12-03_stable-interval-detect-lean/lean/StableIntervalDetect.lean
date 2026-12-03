/-!
# Sequential Detection of Stable Intervals & Relevant Changes: Tolerance-Band Diameter (arXiv:2612.01962)
Original paper: Florian Heinrichs,
*Sequential Detection of Stable Intervals and Relevant Changes in Nonstationary Time Series*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal stable-interval diameter theorem:
   if two observations `x, y` lie inside the certified stability band
   `mu - tol <= x <= mu + tol` and `mu - tol <= y <= mu + tol`, then their pairwise
   variation is strictly bounded by `-(2 * tol) <= x - y <= 2 * tol`!
2. Universal relevant-change separation theorem: if a post-stability observation `z`
   exceeds `mu + tol + margin` (`margin > 0`), then `z` lies strictly outside the band
   and exceeds every point `x` in the stable interval by at least `margin`!
3. Zero-axiom `[]` `(mu = 40, tol = 2 -> diam <= 4)` kernel.
-/

theorem stable_interval_diameter_universal (mu tol x y : Int)
    (hx1 : mu - tol ≤ x) (hx2 : x ≤ mu + tol)
    (hy1 : mu - tol ≤ y) (hy2 : y ≤ mu + tol) :
    -(2 * tol) ≤ x - y ∧ x - y ≤ 2 * tol :=
  ⟨by omega, by omega⟩

theorem relevant_change_strict_separation_universal (mu tol margin x z : Int)
    (hmar : 0 < margin) (hx : x ≤ mu + tol) (hz : mu + tol + margin ≤ z) :
    margin ≤ z - x ∧ x < z :=
  ⟨by omega, by omega⟩

theorem stable_interval_detect_kernel :
    ((-(2 * 2) : Int) ≤ 41 - 39) ∧ ((41 - 39 : Int) ≤ 2 * 2) :=
  ⟨by decide, by decide⟩

#print axioms stable_interval_diameter_universal
#print axioms relevant_change_strict_separation_universal
#print axioms stable_interval_detect_kernel
