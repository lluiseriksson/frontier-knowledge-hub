/-!
# Deposit-Contract Public Goods Game: Compliance Payoff-Dominance Theorem (arXiv:2612.01894)
Original paper: Shulan Li, Yuting Dong, Wenli Ding, Jun He, and Attila Szolnoki,
*Enforced engagement drives successive transitions toward public cooperation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal deposit-contract cooperation-dominance theorem (`u_coop = B - c`, `u_def = B - d`):
   proves that complying strictly beats defecting (`B - d < B - c`) IFF forfeited deposit exceeds
   cooperation cost (`c < d`), with exact incentive surplus `(B - c) - (B - d) = d - c`!
2. Zero-axiom `[]` `(B = 100, c = 20, d = 35 -> u_coop = 80 > 65 = u_def, surplus = 15)` kernel.
-/

theorem deposit_pgg_compliance_dominance_universal (B c d : Int) :
    (B - d < B - c ↔ c < d) ∧ (B - c) - (B - d) = d - c :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem deposit_pgg_coop_kernel :
    ((100 - 35 : Int) < 100 - 20) ∧ ((100 - 20 : Int) - (100 - 35) = 35 - 20) :=
  ⟨by decide, rfl⟩

#print axioms deposit_pgg_compliance_dominance_universal
#print axioms deposit_pgg_coop_kernel
