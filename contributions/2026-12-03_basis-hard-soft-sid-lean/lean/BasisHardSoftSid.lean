/-!
# BASIS Hard-Soft Semantic ID Convex Interpolation Enclosure (arXiv:2612.01761)
Original paper: Yang Cao, Wei Zhang,
*BASIS: Bridging Hard and Soft Semantic IDs for Graph-based Recommendation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal convex-blend enclosure proving `a * sH + (d - a) * sS` lies inside `[d * sS, d * sH]` for `0 <= a <= d` and `sS <= sH`, recovering pure soft at `a = 0` and pure hard at `a = d`:
2. Zero-axiom `[]` hard-soft SID kernel.
-/

theorem basis_blend_enclosure (a d sS sH : Int)
    (ha : 0 ≤ a) (had : a ≤ d) (hs : sS ≤ sH) :
    d * sS ≤ a * sH + (d - a) * sS ∧ a * sH + (d - a) * sS ≤ d * sH := by
  have h1 : 0 ≤ a * (sH - sS) := Int.mul_nonneg ha (by omega)
  have h2 : 0 ≤ (d - a) * (sH - sS) := Int.mul_nonneg (by omega) (by omega)
  rw [Int.mul_sub] at h1 h2
  have e : (d - a) * sS = d * sS - a * sS := Int.sub_mul d a sS
  have e2 : (d - a) * sH = d * sH - a * sH := Int.sub_mul d a sH
  exact ⟨by omega, by omega⟩

theorem basis_kernel : ((4 * 68) : Int) ≤ 3 * 84 + 1 * 68 ∧ ((3 * 84 + 1 * 68) : Int) ≤ 4 * 84 := by
  exact ⟨by decide, by decide⟩

#print axioms basis_blend_enclosure
#print axioms basis_kernel
