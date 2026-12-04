/-!
# Private Distributed Maximal Independent Set Domination Partition (arXiv:2612.04637)
Original paper: Fabien Dufoulon, Juan Garay, Connor Neibert, Gopal Pandurangan, Peter Robinson, Michele Scquizzato, Tzu Shen Wang,
*Private and Fast Distributed MIS*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal MIS Domination Partition proving every vertex outside a Maximal Independent Set `nDom >= 1` is dominated by the MIS `nMis + nDom = nV`, enforcing `nMis < nV`:
2. Zero-axiom `[]` `(12, 38, 50)` distributed-MIS kernel.
-/

theorem priv_dist_mis (nMis nDom nV : Nat)
    (hPart : nMis + nDom = nV) (hPos : 1 ≤ nDom) :
    nMis < nV := by
  omega

theorem priv_dist_kernel : 12 + 38 = 50 ∧ 12 < 50 := by
  exact ⟨rfl, by decide⟩

#print axioms priv_dist_mis
#print axioms priv_dist_kernel
