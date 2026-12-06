# Sweep #14342 — Saikia (arXiv:2611.28840): Congruences Modulo Powers of 2 and 3 for Lin's Function PDO_t(n) (`arXiv:2611.28840`, Cycle #1230)

- **Date:** 2026-12-06
- **Paper:** *Congruences modulo powers of 2 and 3 for Lin's function PDO_t(n)*, `arXiv:2611.28840` (`math.NT`)
- **Contribution:** [#13399 — `contributions/2026-12-06_saikia_pdo_t_partition_congruences_powers_2_3/NOTE.md`](../contributions/2026-12-06_saikia_pdo_t_partition_congruences_powers_2_3/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-14372` | **Lemma ID:** `LEM-2026-12-06-333316589`
- **Verification:** **CLEAN PASS** — verify_saikia_pdo_t_partition_congruences_powers_2_3.py PASS 314/314 + SaikiaPDOTPartitionCongruences.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `d9ebe65ee8e710096fb660ae3a264781e6638eaf76b6d48d6544caf318feebc6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 314/314 exact formal q-series checks up to q^{190} for PDO_t(3N) mod 8, PDO_t(6N) mod 32, PDO_t(12N) mod 32, and Theorem thm:mod3class.
Confirmed exact exclusion of residues 5 and 7 (mod 8) and 3n+2 (mod 3) across {s^2, 2s^2, 3s^2, 6s^2}.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems including odd_sq_mod8_eq_one, progression_3n2_never_square, and two_pow_step_3m.
