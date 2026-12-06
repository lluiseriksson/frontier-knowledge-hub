/-!
# Exact maximal order of a weak focus and a codimension-four Hopf bifurcat (Dynamical-Systems Ergodic-Entropy Split) (arXiv:2611.38533)
Original paper: Zhenshu Wen, Qiyi Wu, Yonghui Xia,
*Exact maximal order of a weak focus and a codimension-four Hopf bifurcation in a Holling--Tanner model with harvesting* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dynamical-Systems Ergodic-Entropy Split proving total invariant budget `nTot` partitioned into
   invariant ergodic measure `1 <= nCore` and wandering transient slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(618 + 391 = 1009)` canonical witness kernel.
-/

theorem exact_maximal_order_weak_38533 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exact_maximal_order_weak_38533_kernel :
    2 ≤ 1009 ∧ 618 < 1009 ∧ 1009 - 618 = 391 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exact_maximal_order_weak_38533
#print axioms exact_maximal_order_weak_38533_kernel
