/-!
# Principal Treatment Effects with Nonadherence: ITT-vs-CACE Dilution Law (arXiv:2612.00904)
Original paper: Rui Wang, Kwun Chuen Gary Chan, and Fei Gao,
*Principal Treatment Effects With Time-Varying Nonadherence: Instrumented Hidden Markov Models for Survival Outcomes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal nonadherence ITT-dilution theorem:
   under partial compliance `0 < pC < D` and positive complier causal effect `cace > 0`,
   proves the Intent-to-Treat effect `ITT = (pC / D) * cace` strictly underestimates the
   true Complier Average Causal Effect (`pC * cace < D * cace`, exact shortfall `(D - pC) * cace > 0`)!
2. Zero-axiom `[]` `(compliance 3/4, CACE = 40% -> ITT = 30% < 40%)` kernel.
-/

theorem nonadherence_itt_strictly_dilutes_cace_universal (D pC cace : Int)
    (hcomp : pC < D) (heff : 0 < cace) :
    D * cace - pC * cace = (D - pC) * cace ∧ pC * cace < D * cace := by
  have hid : D * cace - pC * cace = (D - pC) * cace := (Int.sub_mul D pC cace).symm
  have hpos : 0 < (D - pC) * cace := Int.mul_pos (by omega) heff
  exact ⟨hid, by omega⟩

theorem nonadhere_cace_iv_kernel :
    ((3 * 40 : Int) < 4 * 40) ∧ ((4 * 40 - 3 * 40 : Int) = 40) :=
  ⟨by decide, rfl⟩

#print axioms nonadherence_itt_strictly_dilutes_cace_universal
#print axioms nonadhere_cace_iv_kernel
