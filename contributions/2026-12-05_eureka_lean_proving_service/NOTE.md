# Cycle #543 — Eureka: Lean Proofs as a Public Research Service

- **arXiv:** [`2611.41292`](https://arxiv.org/abs/2611.41292) ([cs.CL])
- **Authors:** Debargha Ganguly et al. (TACC / UT Austin)
- **Domain:** Automated Theorem Proving / Lean 4 Infrastructure & Token Economics
- **Slug:** `eureka_lean_proving_service`

## Paper Summary & Audit Notes

*Eureka* evaluates an open-weight Lean 4 proving service (`DeepSeek-V4.1-Flash` + 1017 update, zero fine-tuning) backed by a shared speculative Lean pool (`lean-beam`) and independent host verification (`Comparator`, allowing only `{propext, Quot.sound, Classical.choice}` with zero `sorry`):

1. **Coverage Across 8 Lean Benchmarks (`2,012` entries, `2,000` distinct problems):**
   - `1,896 / 2,012` proved (`94.23%`), `1,884 / 2,000` distinct (`94.20%`, accounting for Putnam 2025's 12 problems inside PutnamBench).
   - Competition math: `670 / 672` PutnamBench (`99.70%`), `12 / 12` Putnam 2025 (`100%`), `5 / 6` IMO 2025 (`83.33%`), `5 / 6` IMO 2026 (`83.33%`).
   - Program verification: `188 / 189` VERINA (`+1` missing-precondition refutation $\implies 100\%$ resolved), `77 / 77` AlgoVeri (agent synthesizes both implementation and proof), `585 / 600` NTP4VC (`+9` refutations $\implies 99.0\%$ resolved).
   - Graduate stochastic processes (`StochBench`): `354 / 450` (`78.67%`), decomposing sharply into `111 / 114` (`97.37%`) on direct Mathlib targets versus `243 / 336` (`72.32%`) on abstracted targets lacking Mathlib definitions (`93 / 96` unsolved = `96.88%` are abstracted).
2. **Prefix-Caching Economics (`15.1B` solved tokens = `\$223.78`):**
   - Under DeepSeek off-peak list pricing (`\$0.15/1M` uncached, `\$0.003/1M` cached = `50x` cache discount, `\$0.60/1M` output = `200x` cached), `96.9%` cached tokens contribute `19.6%` of solved cost while `1.3%` reasoning tokens contribute `51.3%`.
   - Mean all-in cost is `\$0.153/entry` (`\$307.24 / 2012`) and `\$0.168/problem` on PutnamBench (`\$112.60 / 672`), scaling at `10x` cached-input price only to `\$0.45/entry` (`\$899.90 / 2012`, well below competing full-coverage systems at `\$3.52`–`\$74`).
3. **Restart Lift & Run Accounting (`3,121` total runs):**
   - First-attempt runs solve `1,679 / 2,012` (`83.45%`); restarts solve `158 + 33 + 26 = 217` more (`72.81%` of restart gains on the second run; Olympiad jumps `5/24 -> 22/24` at `5.3x` mean/proof cost).

## Verification Artifacts

- [`EurekaLeanProvingService.lean`](EurekaLeanProvingService.lean): 20 constructive theorems in Lean 4.36.0 (`-DwarningAsError=true`, `#print axioms` audited cleanly: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
- [`verify_eureka_lean_proving_service.py`](verify_eureka_lean_proving_service.py): Pure-stdlib zero-float exact rational verifier (`python3 -W error`) covering benchmark tallies, code/math splits, token-pricing cache invariance, `10x` cache multiplier consistency, and exact Wilson `95%` intervals, emitting a deterministic SHA-256 certificate.
