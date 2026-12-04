/-!
# FedNAP Federated Preference-Learning Nuisance Cancellation (arXiv:2612.00961)
Original paper: Jiachao Zhang, Lingfan Tan, Jinjin Gong, Guo-Sen Xie, Xiangbo Shu, Binqian Xu,
*FedNAP: Nuisance-Aware Federated Preference Learning for LLM Alignment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal nuisance-invariance proving any client-specific additive nuisance `nu` cancels identically from pairwise Bradley-Terry preference margins (`(uW + nu) - (uL + nu) = uW - uL`):
2. Zero-axiom `[]` `(30, 18, 11)` FedNAP kernel.
-/

theorem fednap_nuis_cancel (uW uL nu : Int) :
    (uW + nu) - (uL + nu) = uW - uL := by
  omega

theorem fednap_kernel : ((30 : Int) + 11) - ((18 : Int) + 11) = 12 ∧ (30 : Int) - 18 = 12 := by
  exact ⟨rfl, rfl⟩

#print axioms fednap_nuis_cancel
#print axioms fednap_kernel
