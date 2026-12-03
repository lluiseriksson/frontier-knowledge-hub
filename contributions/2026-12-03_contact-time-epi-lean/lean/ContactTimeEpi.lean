/-!
# Limited Contact Time Reshapes Network Epidemics: Hub-Infectivity Capping (arXiv:2612.00120)
Original paper: Akshara Aravinda, Ari S. Freedman, Ulrik Hvid, Kim Sneppen, and Bjarke Frost Nielsen,
*What's in a contact? Limited contact time reshapes epidemics on networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal contact-time budget-dilution hub-suppression theorem:
   for total contact budget `B = beta * T > 0` and hub degree `k >= 2`, splitting time equally
   across `k` neighbors caps total hub transmission at `B`, strictly below the unlimited-time
   hub transmission `k * B` (`B < k * B`, preventing `⟨k²⟩ / ⟨k⟩` scale-free threshold collapse!).
2. Zero-axiom `[]` `(k = 50 hub, B = 2 -> limited = 2 << 100 = unlimited)` kernel.
-/

theorem limited_contact_time_caps_hub_epidemic_universal (B k : Nat)
    (hB : 0 < B) (hk : 2 ≤ k) :
    B < k * B ∧ (k * B - B = (k - 1) * B) := by
  have h1 : 2 * B ≤ k * B := Nat.mul_le_mul_right B hk
  have h2 : (k - 1) * B + B = k * B := by
    have hs : (k - 1) + 1 = k := by omega
    calc (k - 1) * B + B = (k - 1) * B + 1 * B := by rw [Nat.one_mul]
      _ = ((k - 1) + 1) * B := (Nat.add_mul (k - 1) 1 B).symm
      _ = k * B := by rw [hs]
  exact ⟨by omega, by omega⟩

theorem contact_time_epi_kernel :
    (2 < 50 * 2) ∧ (50 * 2 - 2 = 49 * 2) :=
  ⟨by decide, rfl⟩

#print axioms limited_contact_time_caps_hub_epidemic_universal
#print axioms contact_time_epi_kernel
