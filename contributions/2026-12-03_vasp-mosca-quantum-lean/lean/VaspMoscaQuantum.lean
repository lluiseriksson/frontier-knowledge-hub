/-!
# VASP Quantum Cryptanalysis Exposure: Mosca's Theorem `X + Y > Z` Urgency Criterion (arXiv:2612.02245)
Original paper: Luciano Juvinski,
*Exposure of Virtual Asset Service Providers to Quantum Cryptanalysis: A Comparative Analysis with the Banking System and Public Blockchains in Brazil and the United*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mosca quantum-migration urgency & safety-margin theorem:
   for confidentiality shelf-life `X`, PQC migration duration `Y`, and CRQC arrival horizon `Z`:
   - If `X + Y <= Z` (safe migration window), shortening migration (`Y2 < Y`) strictly widens safety
     margin `Z - (X + Y) < Z - (X + Y2)`,
   - If `Z < X + Y` (exposed to Harvest-Now-Decrypt-Later!), delaying migration by `d >= 1` strictly
     worsens the exposure window `(X + Y) - Z < (X + Y + d) - Z`!
2. Zero-axiom `[]` `(X = 10 yr, Y = 5 yr, Z = 12 yr -> 15 > 12 -> 3 yr HNDL exposure)` kernel.
-/

theorem mosca_quantum_migration_urgency_universal (X Y Y2 Z d : Nat)
    (hd : 1 ≤ d) :
    (X + Y ≤ Z → Y2 < Y → Z - (X + Y) < Z - (X + Y2)) ∧
    (Z < X + Y → (X + Y) - Z < (X + Y + d) - Z) :=
  ⟨fun hsafe hlt => by omega, fun hexp => by omega⟩

theorem vasp_mosca_quantum_kernel :
    (12 < 10 + 5) ∧ (10 + 5 - 12 = 3) ∧ (5 + 3 ≤ 10) :=
  ⟨by decide, rfl, by decide⟩

#print axioms mosca_quantum_migration_urgency_universal
#print axioms vasp_mosca_quantum_kernel
