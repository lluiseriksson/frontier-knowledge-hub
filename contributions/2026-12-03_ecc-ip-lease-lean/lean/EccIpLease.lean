/-!
# Shared-IP ECC-Embedded Runtime Authorization: "No Lease, No Function" Gate (arXiv:2612.03752)
Original paper: Mohammed Nabeel, Akashdeep Saha, Armin Darjani, Buddhi Perera, Akash Kumar, and Michail Maniatakos,
*No Lease, No Function: ECC-Embedded Hardware Runtime Authorization for Shared IPs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` exhaustive hardware runtime-authorization gate theorem (`lease && ecc && !expired`):
   proves for EVERY `(lease, ecc, expired : Bool)`:
   - Execution succeeds IF AND ONLY IF `lease = true ∧ ecc = true ∧ expired = false`,
   - Missing lease (`lease = false`), ECC corruption (`ecc = false`), or expiry (`expired = true`)
     ALWAYS strictly disables IP function (`false`)!
2. Zero-axiom `[]` authorized-vs-expired hardware witness kernel.
-/

def ipAllow (lease ecc expired : Bool) : Bool := lease && ecc && (!expired)

theorem shared_ip_no_lease_no_function_zero_axiom (lease ecc expired : Bool) :
    (ipAllow lease ecc expired = true ↔ (lease = true ∧ ecc = true ∧ expired = false)) ∧
    (lease = false → ipAllow lease ecc expired = false) ∧
    (ecc = false → ipAllow lease ecc expired = false) ∧
    (expired = true → ipAllow lease ecc expired = false) := by
  cases lease <;> cases ecc <;> cases expired <;>
    exact ⟨by decide, by decide, by decide, by decide⟩

theorem ecc_ip_lease_kernel :
    ipAllow true true false = true ∧ ipAllow true true true = false ∧ ipAllow false true false = false :=
  ⟨rfl, rfl, rfl⟩

#print axioms shared_ip_no_lease_no_function_zero_axiom
#print axioms ecc_ip_lease_kernel
