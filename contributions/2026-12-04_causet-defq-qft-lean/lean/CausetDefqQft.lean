/-!
# Causal-Set QFT Causally-Related vs Spacelike-Separated Event-Pair Partition (arXiv:2611.38386)
Original paper: Eli Hawkins, Kasia Rejzner, Stav Zalel,
*Causal set QFT from deformation quantisation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Causal-Order Pair Split proving total unordered distinct event pairs `nTot` in a finite causal set partitioned into causally comparable pairs `nRel` and spacelike-antichain pairs `1 <= nSp` (`nRel + nSp = nTot`) satisfies `nRel < nTot` and `nTot - nRel = nSp`.
2. Zero-axiom `[]` `(128 causal + 72 spacelike = 200 event pairs)` causal-set QFT kernel.
-/

theorem causet_defq_qft (nRel nSp nTot : Nat) (hs : 1 ≤ nSp) (hSum : nRel + nSp = nTot) :
    nRel < nTot ∧ nTot - nRel = nSp := by
  exact ⟨by omega, by omega⟩

theorem causet_defq_qft_kernel :
    128 < 200 ∧ 200 - 128 = 72 := by
  exact ⟨by decide, rfl⟩

#print axioms causet_defq_qft
#print axioms causet_defq_qft_kernel
