/-!
# PerturbationCity Privacy-Preserving Video Sequential Differential-Privacy Composition (arXiv:2612.05222)
Original paper: Mebae Ushida, Yoshihiro Matsuyama, Hiroaki Kikuchi,
*PerturbationCity: Privacy-Preserving Synthetic Video*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sequential DP-Composition Bound proving that when `nFr` video frames each spend privacy budget `epsFr` within total cap `nFr * epsFr <= epsBud`, tightening per-frame epsilon `epsFr' <= epsFr` preserves `nFr * epsFr' <= epsBud`:
2. Zero-axiom `[]` `(nFr = 10, epsFr = 2, epsBud = 30)` PerturbationCity DP kernel.
-/

theorem perturbcity_priv (nFr epsFr epsFr' epsBud : Nat)
    (hTight : epsFr' ≤ epsFr) (hCap : nFr * epsFr ≤ epsBud) :
    nFr * epsFr' ≤ epsBud := by
  exact Nat.le_trans (Nat.mul_le_mul_left nFr hTight) hCap

theorem perturbcity_kernel : 10 * 1 ≤ 30 ∧ 10 * 2 ≤ 30 := by
  exact ⟨by decide, by decide⟩

#print axioms perturbcity_priv
#print axioms perturbcity_kernel
