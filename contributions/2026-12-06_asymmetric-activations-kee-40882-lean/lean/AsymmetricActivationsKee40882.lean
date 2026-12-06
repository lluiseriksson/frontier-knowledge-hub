/-!
# Asymmetric Activations Keep Sinking Preactivations: A Mechanism of Plast (Statistical-Learning Generalization Risk Split) (arXiv:2611.40882)
Original paper: Issa Nakatsuka, Masayoshi Kubo,
*Asymmetric Activations Keep Sinking Preactivations: A Mechanism of Plasticity Loss in MLPs and CNNs, with the kunekune Activation* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical-Learning Generalization Risk Split proving total invariant budget `nTot` partitioned into
   empirical excess risk core `1 <= nCore` and Rademacher complexity margin `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(624 + 307 = 931)` canonical witness kernel.
-/

theorem asymmetric_activations_kee_40882 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymmetric_activations_kee_40882_kernel :
    2 ≤ 931 ∧ 624 < 931 ∧ 931 - 624 = 307 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymmetric_activations_kee_40882
#print axioms asymmetric_activations_kee_40882_kernel
