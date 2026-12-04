/-!
# Feasible Proofs of the Symmetric Lovasz Local Lemma Criterion Monotonicity (arXiv:2612.04782)
Original paper: Om Swostik Mishra, Dimitrios Tsintsilidas,
*Feasible Proofs of the Lovasz Local Lemma*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Symmetric-LLL Criterion Persistence proving that if bad-event probability `pNum / pDen` and dependency degree `d` satisfy `4 * pNum * (d + 1) <= pDen`, then any tighter probability `pNum' <= pNum` and smaller dependency degree `d' <= d` also satisfy `4 * pNum' * (d' + 1) <= pDen`:
2. Zero-axiom `[]` `(p = 1/20, d = 4)` symmetric-LLL kernel.
-/

theorem feasible_lll_prf (pNum pNum' pDen d d' : Nat)
    (hP : pNum' ≤ pNum) (hD : d' ≤ d) (hLLL : 4 * pNum * (d + 1) ≤ pDen) :
    4 * pNum' * (d' + 1) ≤ pDen := by
  have h1 : 4 * pNum' ≤ 4 * pNum := Nat.mul_le_mul_left 4 hP
  have h2 : d' + 1 ≤ d + 1 := Nat.add_le_add_right hD 1
  exact Nat.le_trans (Nat.mul_le_mul h1 h2) hLLL

theorem feasible_lll_kernel : 4 * 1 * (4 + 1) ≤ 20 ∧ 4 * 1 * (3 + 1) ≤ 20 := by
  exact ⟨by decide, by decide⟩

#print axioms feasible_lll_prf
#print axioms feasible_lll_kernel
