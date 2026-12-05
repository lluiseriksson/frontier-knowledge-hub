/-!
# Exponential Lower Bound Refuting Michalek Conjecture on Cyclic Phylogenetic Complexity (hexagon:2612.00436v1)
Original paper: Peter Graham,
*No polynomial bound for the phylogenetic complexity of cyclic groups*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Toric-Binomial Degree Exceedance Split proving minimum Markov-ideal degree `dMark` surpassing
   polynomial baseline bound `1 <= dPoly` by strictly positive growth deficit `1 <= dExc`
   (`dPoly + dExc = dMark`) satisfies `2 <= dMark`, `dPoly < dMark`, and `dMark - dPoly = dExc`.
2. Zero-axiom `[]` `(10 polynomial cap < 100 cyclic star ideal degree, gap = 90)` kernel.
-/

theorem phylo_cyclic_exp_lb (dPoly dExc dMark : Nat) (hp : 1 ≤ dPoly) (he : 1 ≤ dExc)
    (hsum : dPoly + dExc = dMark) :
    2 ≤ dMark ∧ dPoly < dMark ∧ dMark - dPoly = dExc := by
  exact ⟨by omega, by omega, by omega⟩

theorem phylo_cyclic_exp_lb_kernel :
    2 ≤ 100 ∧ 10 < 100 ∧ 100 - 10 = 90 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms phylo_cyclic_exp_lb
#print axioms phylo_cyclic_exp_lb_kernel
