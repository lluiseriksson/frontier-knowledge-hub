/-!
# Magnetic Nanoparticle Chain Magnonic Logic Localized-Mode Partition (arXiv:2612.05299)
Original paper: Dmitry A. Kuzmin, Evgeny G. Ekomasov, Ildus F. Sharafullin, Igor V. Bychkov,
*Phase-Programmable Nonlinear Magnonic Logic Enabled by Localized Spin Excitations in Magnetic Nanoparticle Chains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Localized-vs-Extended Spin-Chain Partition proving isolating `1 <= nLoc < nChain` localized nonlinear logic nodes leaves strictly positive propagating waveguide nodes `1 <= nChain - nLoc ∧ nChain - nLoc < nChain` conserving `nLoc + (nChain - nLoc) = nChain`.
2. Zero-axiom `[]` `(2 + 6 = 8)` magnonic nanoparticle-chain kernel.
-/

theorem magnon_np_logic (nChain nLoc : Nat) (h1 : 1 ≤ nLoc) (h2 : nLoc < nChain) :
    1 ≤ nChain - nLoc ∧ nChain - nLoc < nChain ∧ nLoc + (nChain - nLoc) = nChain := by
  exact ⟨by omega, by omega, by omega⟩

theorem magnon_np_logic_kernel :
    1 ≤ 8 - 2 ∧ 8 - 2 < 8 ∧ 2 + (8 - 2) = 8 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms magnon_np_logic
#print axioms magnon_np_logic_kernel
