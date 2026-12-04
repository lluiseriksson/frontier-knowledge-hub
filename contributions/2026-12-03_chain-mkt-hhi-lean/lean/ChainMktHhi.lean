/-!
# Blockchain Data Marketplace Herfindahl-Hirschman Concentration Enclosure (arXiv:2612.03030)
Original paper: Teruaki Hayashi, Takumi Shimizu, Hiroyasu Matsushima,
*Decentralized in design, concentrated in operation: Why a blockchain-based data marketplace did not become a sustained market*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-participant HHI concentration upper bound (`s1^2 + s2^2 + s3^2 <= (s1 + s2 + s3)^2` for `s1, s2, s3 : Nat`) attaining equality at monopoly concentration:
2. Zero-axiom `[]` 85%-10%-5% marketplace concentration kernel.
-/

theorem marketplace_hhi_le_monopoly (s1 s2 s3 : Nat) :
    s1 * s1 + s2 * s2 + s3 * s3 ≤ (s1 + s2 + s3) * (s1 + s2 + s3) := by
  have e : (s1 + s2 + s3) * (s1 + s2 + s3) =
      s1 * s1 + s2 * s2 + s3 * s3 + 2 * (s1 * s2) + 2 * (s2 * s3) + 2 * (s1 * s3) := by
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add,
        Nat.mul_add, Nat.mul_add, Nat.mul_comm s2 s1, Nat.mul_comm s3 s1, Nat.mul_comm s3 s2]
    omega
  omega

theorem chain_mkt_kernel : 85 * 85 + 10 * 10 + 5 * 5 ≤ 100 * 100 ∧ 100 * 100 < 3 * (85 * 85 + 10 * 10 + 5 * 5) := by
  exact ⟨by decide, by decide⟩

#print axioms marketplace_hhi_le_monopoly
#print axioms chain_mkt_kernel
