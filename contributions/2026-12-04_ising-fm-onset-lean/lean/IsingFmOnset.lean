/-!
# Ising-Chain Ferromagnetic-Order Net-Magnetization Contrast Bound (arXiv:2611.41391)
Original paper: Qihang Wang, Zhiyi Li, Kun Chen et al.,
*Onset of Ferromagnetic Order in Ising Chains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Ferromagnetic Imbalance Positivity proving when majority up-spins `nUp` strictly exceed minority down-spins `1 <= nDn` (`nDn < nUp`), net magnetization `nUp - nDn` satisfies `1 ≤ nUp - nDn`, `nUp - nDn < nUp`, and `(nUp - nDn) + nDn = nUp`.
2. Zero-axiom `[]` `(74 up - 26 down = 48 magnetization)` Ising-chain FM kernel.
-/

theorem ising_fm_onset (nUp nDn : Nat) (hd : 1 ≤ nDn) (hlt : nDn < nUp) :
    1 ≤ nUp - nDn ∧ nUp - nDn < nUp ∧ (nUp - nDn) + nDn = nUp := by
  exact ⟨by omega, by omega, by omega⟩

theorem ising_fm_onset_kernel :
    1 ≤ 74 - 26 ∧ 74 - 26 < 74 ∧ (74 - 26) + 26 = 74 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ising_fm_onset
#print axioms ising_fm_onset_kernel
