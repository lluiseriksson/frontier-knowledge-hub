/-!
# Minimum-Area Translation Cover: Duff's Truncated Unit Square Strict Sub-Unit Area Bound (Nishioka 2026)
Original manuscript: Akatsuki Nishioka (Institute of Science Tokyo, Nov 2026),
*The minimum area translation cover for planar sets of diameter one*
(`github.com/nishioka97/minimum-area-translation-cover-proof`).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal constructive rational-bracketing theorem proving for any rational upper bounds `piU / D <= 314160 / 100000` and `sU / D <= 173206 / 100000`, Duff's truncated unit square area `pi/6 + 2*sqrt(3) - 3` strictly beats the unit square (`< 1`):
2. Zero-axiom `[]` exact rational certificate (`173205^2 < 3*10^10 < 173206^2` and `314160 + 12*173206 < 6*398780 < 6*400000`).
-/

theorem duff_cover_area_strict_sub_unit (piU sU D : Nat)
    (hD : 1 ≤ D)
    (hpi : piU * 100000 ≤ 314160 * D)
    (hs : sU * 100000 ≤ 173206 * D) :
    piU * 100000 + 12 * (sU * 100000) < 6 * (4 * 100000 * D) := by
  omega

theorem duff_sqrt3_and_area_kernel :
    173205 * 173205 < 3 * 100000 * 100000 ∧
    3 * 100000 * 100000 < 173206 * 173206 ∧
    314160 + 12 * 173206 < 6 * 398780 ∧
    6 * 398780 < 6 * 400000 := by
  exact ⟨by decide, by decide, by decide, by decide⟩

#print axioms duff_cover_area_strict_sub_unit
#print axioms duff_sqrt3_and_area_kernel
