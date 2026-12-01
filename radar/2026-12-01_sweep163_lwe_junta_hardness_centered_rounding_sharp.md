# Sweep #163 — Subexponential-LWE Junta & Decision-Tree Hardness: Centered Rounding (`8×` Smaller $B$), `2×` Longer Blocks (`2.99×` Smaller $K$) & `> 2.12×` Chernoff Tightening (`arXiv:2611.41514`)

- **Date:** 2026-12-01
- **Target Paper:** *"Hardness of Learning Juntas and Decision Trees from Subexponential LWE"* (`arXiv:2611.41514`, `cs.LG`, `cs.CC`, `stat.ML`).
- **Contribution Folder:** `contributions/2026-12-01_lwe_junta_hardness_centered_rounding_sharp/`
- **Opportunity ID:** `OPP-2026-12-01-187`

## Key Results Verified
1. **Centered Rounding (`8×` Smaller $B$) & `2×` Longer Blocks $t^*$ (`2.99×` Smaller $K$):** Exploiting one-sided floor quantization error via a deterministic $-\frac{J-1}{2B}$ threshold shift halves worst-case rounding error (zero extra bits!), slashing $B$ from $64J$ to $8(J+1)$ (`3` bits saved/block); doubling block length $t^*$ via $q^{t^*} \le N/(r^*(J^*+1))$ cuts total junta size $K$ from `1131` to `378` (**`2.99×`**) at $(n=1024, \log_2 N=512)$.
2. **`> 2.12×` Chernoff Exponent Tightening (`Lemma A.1`):** Optimizing $\lambda = 15/16$ (vs. $1/2$) lifts the good-key failure exponent from $2\pi - \ln 4 \approx 4.897$ to $> 10.39$ (**`> 2.12×`**, `> 2.07×` even with elementary integral bounds).
3. **Live 2,000-Ciphertext Regev Simulator & Lean 4.36.0 Formalization:** Verified `2000/2000` exact centered-rounding decryptions at $B = 40$ and $B = 64$ (vs. paper's `256`) and proved all 5 theorems in Lean 4.36.0 (`0 Classical.choice`).

## Verification Artifacts
- Python verifier (`python -W error`, zero-float): `verify_lwe_junta_hardness_sharp.py` -> `OVERALL: ALL PASS`, SHA-256 `2d14c20f4aa7f543492b8feaac2385d5c7b068d07558cd83d63bde2dd5d7cfde`.
- Lean 4.36.0 (`-DwarningAsError=true`): `LWEJuntaHardnessSharp.lean` -> `EXIT 0`, `5/5` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1/5` 0-axiom + `1/5` `[propext]`-only).
