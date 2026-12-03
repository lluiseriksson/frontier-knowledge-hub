# Primon Gas Dynamics & Number-Field RH: Constructive Lean 4 Strict Monotonicity of Nicolas Primorial Quotients, Critical RH Threshold & Zero-Axiom N_6 Cert

- **Original Paper:** Emre Alkan, [arXiv:2612.01091](https://arxiv.org/abs/2612.01091)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3da04d5108f19220`), Lean 4.36.0 `4/4` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_primon_gas_nicolas.py`](src/verify_primon_gas_nicolas.py), [`lean/PrimonGasNicolas.lean`](lean/PrimonGasNicolas.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Emre Alkan ([arXiv:2612.01091](https://arxiv.org/abs/2612.01091), *Primon Gas Dynamics and Riemann Hypothesis for all Number Fields*) connects the Riemann Hypothesis for any number field `K` to the universal critical inverse temperature threshold `β_c(K) = 2 - Θ_K >= 3/2` of the truncated primon gas via primorials and Euler's totient function.

## Our Verified Contribution

1. **Primorial-Totient Strict Monotonicity, RH Critical Threshold Equivalence & Zero-Axiom `N_6` Cert (Lean 4 `4/4`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively for arbitrary prime lists `ps : List Nat` (`∀ p ∈ ps, 2 ≤ p`): (a) exact positivity and dominance `0 < Φ(ps) <= P(ps)`; (b) strict monotonicity of the Nicolas quotient `P(ps) / Φ(ps)` under appending any prime `p >= 2`: `P(ps) * Φ(p :: ps) < P(p :: ps) * Φ(ps)`; (c) cleared-denominator equivalence `2 - t/d >= 3/2 <-> t/d <= 1/2` for Alkan's RH threshold; and (d) **ZERO-AXIOM `[]`** verification of `N_6 = 30030, Φ(N_6) = 5760, N_6 / Φ(N_6) = 1001/192 > 5`.
2. **109-Check Primorial, Euler Partition-of-Unity & RH-Threshold Audit (Python `0/0/0`):** Audits the first 10 primorials (`p_1..p_10 = 2..29`), 90 truncated bosonic Euler partition-of-unity identities, and 9 RH threshold checks.
