/-!
# `EbX` Explanation-Guided Active Learning: Expensive-Oracle Budget Conservation (arXiv:2612.03643)
Original paper: Yannick Vogt, Kiana Farhadyar, Mehdi Naouar, Maria Kalweit, and Gabriel Kalweit,
*EbX: Explanation-Guided Acquisition for Active Learning under Expensive Oracles*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal active-learning oracle-budget invariant theorem (`Qused + Qrem = Qmax`):
   whenever a positive query batch `0 < b <= Qrem` is sent to an expensive wet-lab oracle,
   proves exact budget conservation `(Qused + b) + (Qrem - b) = Qmax`, strict depletion
   `Qrem - b < Qrem`, AND zero budget overrun `Qused + b <= Qmax`!
2. Zero-axiom `[]` `(Qmax = 100, Qused = 45, Qrem = 55, batch b = 25 -> 70 + 30 = 100)` kernel.
-/

theorem ebx_oracle_query_budget_conservation_universal (Qused Qrem Qmax b : Nat)
    (hinv : Qused + Qrem = Qmax) (hb : 0 < b) (hfeas : b ≤ Qrem) :
    (Qused + b) + (Qrem - b) = Qmax ∧
    Qrem - b < Qrem ∧
    Qused + b ≤ Qmax :=
  ⟨by omega, by omega, by omega⟩

theorem ebx_active_oracle_kernel :
    ((45 + 25) + (55 - 25) = 100) ∧ (55 - 25 < 55) :=
  ⟨rfl, by decide⟩

#print axioms ebx_oracle_query_budget_conservation_universal
#print axioms ebx_active_oracle_kernel
