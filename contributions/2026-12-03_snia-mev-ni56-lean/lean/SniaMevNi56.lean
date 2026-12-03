/-!
# Type Ia Supernova `⁵⁶Ni → ⁵⁶Co → ⁵⁶Fe` Decay Chain: Exact Mass-56 Conservation (arXiv:2612.04337)
Original paper: Nikita S. Khatiya, Dhruv S. Bal, Dieter H. Hartmann, Lih-Sin The, Yong Sheng, et al.,
*Signatures of Nucleosynthesis from Type Ia Supernovae in the MeV Background*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-isotope SN Ia radioactive decay-step conservation & monotonicity theorem:
   for current abundances `(nNi, nCo, nFe)` and decay transfers `0 < d1 <= nNi`, `0 <= d2 <= nCo`,
   proves:
   - Exact total `A = 56` nuclei conservation `(nNi - d1) + (nCo + d1 - d2) + (nFe + d2) = nNi + nCo + nFe`,
   - Strict `⁵⁶Ni` depletion `nNi - d1 < nNi` and monotone `⁵⁶Fe` accumulation `nFe <= nFe + d2`!
2. Zero-axiom `[]` `(initial 1000 Ni -> step 1: 800 Ni + 200 Co + 0 Fe = 1000)` kernel.
-/

theorem snia_ni56_co56_fe56_chain_step_universal (nNi nCo nFe d1 d2 : Int)
    (hd1 : 0 < d1) (hd2 : 0 ≤ d2) :
    (nNi - d1) + (nCo + d1 - d2) + (nFe + d2) = nNi + nCo + nFe ∧
    nNi - d1 < nNi ∧ nFe ≤ nFe + d2 :=
  ⟨by omega, by omega, by omega⟩

theorem snia_mev_ni56_kernel :
    ((1000 - 200) + (0 + 200 - 0) + (0 + 0) : Int) = 1000 ∧ ((800 : Int) < 1000) :=
  ⟨rfl, by decide⟩

#print axioms snia_ni56_co56_fe56_chain_step_universal
#print axioms snia_mev_ni56_kernel
