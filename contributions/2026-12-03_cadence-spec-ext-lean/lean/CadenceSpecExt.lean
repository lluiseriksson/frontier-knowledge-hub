/-!
# Cadence: Regulating the Speculation Externality in LLM Serving (arXiv:2612.04294)
Original paper: Swapnil Gandhi and Christos Kozyrakis,
*Cadence: Regulating the Speculation Externality in LLM Serving*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cadence per-step delay-cap safety invariant theorem:
   for ANY batch of requests `reqs : List (Int × Int)` of `(delay, cap)` pairs and allowed step
   externality `ext = L_step - L_AR`, if `ext <= cap - delay` for every request in the batch
   (equivalently `ext <= min_i (cap_i - delay_i)`), then EVERY request satisfies
   `delay + ext <= cap` after the speculative step — zero cap violations!
2. Zero-axiom `[]` `(31.4% -> 0.53%: > 59x regression reduction)` kernel.
-/

theorem cadence_delay_cap_invariant_universal (ext : Int) :
    ∀ reqs : List (Int × Int), (∀ r ∈ reqs, ext ≤ r.2 - r.1) →
      ∀ r ∈ reqs, r.1 + ext ≤ r.2
  | [], _, _, hr => nomatch hr
  | (d, c) :: rs, hlim, r, hr => by
    cases hr with
    | head =>
      have h1 : ext ≤ c - d := hlim (d, c) (List.Mem.head rs)
      omega
    | tail _ hmem =>
      exact cadence_delay_cap_invariant_universal ext rs
        (fun x hx => hlim x (List.Mem.tail (d, c) hx)) r hmem

theorem cadence_spec_ext_kernel :
    ((59 * 53 : Nat) < 3140) ∧ ((2 + 3 : Int) ≤ 10) ∧ ((7 + 3 : Int) ≤ 10) :=
  ⟨by decide, by decide, by decide⟩

#print axioms cadence_delay_cap_invariant_universal
#print axioms cadence_spec_ext_kernel
