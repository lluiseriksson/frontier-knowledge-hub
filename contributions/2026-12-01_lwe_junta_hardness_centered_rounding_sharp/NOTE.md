# Centered Rounding (`8×` Smaller Alphabet), Doubled Block Lengths (`2.99×` Smaller Junta Size), and `> 2.12×` Chernoff Tightening for LWE Junta & Decision-Tree Hardness

- **Target Paper:** *"Hardness of Learning Juntas and Decision Trees from Subexponential LWE"*, `arXiv:2611.41514` (`cs.LG`, `cs.CC`, `stat.ML`).
- **Hub Contribution:** Contrib #164 / Sweep #163 / `OPP-2026-12-01-187`.
- **Verification Status:** `OVERALL: ALL PASS` (`verify_lwe_junta_hardness_sharp.py`, pure-stdlib zero-float exact $\mathbb{Z}/\mathbb{Q}$, SHA-256 `2d14c20f4aa7f543492b8feaac2385d5c7b068d07558cd83d63bde2dd5d7cfde`) + zero-dependency Lean 4.36.0 (`LWEJuntaHardnessSharp.lean`, `5/5` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1/5` **0-axiom** + `1/5` `[propext]`-only).

---

## Summary of Unconditional Results

`arXiv:2611.41514` proves distribution-free improper PAC learning hardness for $\kappa(N)$-juntas and $2^{\kappa(N)}$-leaf decision trees under subexponential LWE via block-enumerated Regev decryption with rounded Boolean features. We establish three unconditional quantitative sharpenings — cutting junta size $K$ by nearly `3×` and more than doubling the good-key failure-rate exponent — together with a live 2,000-ciphertext simulator and Lean 4.36.0 formalization:

### 1. Centered Rounding (`8×` Smaller Alphabet $B \ge 8(J+1)$) & `2×` Longer Blocks $t^*$ (`2.99×` Smaller Junta Size $K$)
- **Halving worst-case rounding error at zero bit cost (`Lemma A.2`):** Because floor quantization $Q(a) = \lfloor B a / q \rfloor$ produces one-sided nonnegative errors $\delta_k = \frac{a_k}{q} - \frac{Q(a_k)}{B} \in [0, 1/B)$, the signed decryption rounding error $z - v = -\delta_w + \sum_{j=1}^J \delta_j$ lies asymmetrically in $(-1/B, J/B)$. Shifting the mod-$B$ decryption threshold by the deterministic constant $-\frac{J - 1}{2B}$ (zero extra feature bits!) centers the error interval to $\left(-\frac{J+1}{2B},\; \frac{J+1}{2B}\right)$ (`centered_rounding_halves_error` in Lean), cutting worst-case error in half!
- **`8×` smaller alphabet ($3$ bits saved per block):** Combined with the exact margin $\frac{1}{4} - \frac{1}{8} = \frac{1}{8}$, setting $B \ge 8(J+1)$ (vs. the paper's $B \ge 64J$, saving `3` bits on every block: $r^* = \lceil\log_2(J+1)\rceil + 3$ vs. $\lceil\log_2 J\rceil + 6$) preserves 100% simultaneous decryption correctness for all $q > 8$ (`centered_decryption_margin_8x_smaller_B` in Lean):
  $$\frac{J+1}{2B} + \frac{|e^\top\rho|}{q} + \frac{1}{2q} < \frac{1}{16} + \frac{1}{8} + \frac{1}{2q} < \frac{1}{4}.$$
- **`2×` longer blocks $t^*$ (`Lemma A.3`):** Replacing the paper's $t = \lfloor \frac{\log N}{2\ell} \rfloor$ (which only uses $q^t \le \sqrt{N}$) with $t^* = \lfloor \frac{\log N - \log(r^*(J^*+1))}{\ell} \rfloor$ (`doubled_block_length_fits_N` in Lean) doubles $t$, halves $J$, and slashes total junta size $K = (J+1)r$ by **`2.99×`** at $(n = 1024, \log_2 N = 512)$ (`K: 1131 -> 378`, `J: 86 -> 41`, `r: 13 -> 9`) — tightening the quantitative lower-bound exponent across Theorems 1 & 2!

### 2. `> 2.12×` Exponential Tightening of `Lemma A.1` Good-Key Failure Rate
- In `Lemma A.1` (`lem:correctness`), fixing Chernoff parameter $\lambda = 1/2$ yields $\Pr[\|e\|_2^2 > 4\sigma^2 M] \le e^{-(2\pi - \ln 4) M} \approx e^{-4.897 M}$.
- Optimizing $\lambda \in (0, 1)$ at clean rational $\lambda = 15/16$ (near $\lambda^* = 1 - 1/(8\pi) \approx 0.9602$) lifts the tail exponent to $\frac{15\pi}{4} - \ln 5 > 10.17$ (**`> 2.07×`** using only the paper's elementary integral bound) and $\frac{15\pi}{4} - \ln 4 > 10.39$ (**`> 2.12×`** via Poisson summation $Z(4\sigma)/Z(\sigma) \to 4$), certified with **0 axioms** in Lean (`chernoff_and_junta_gain_certificates`).

### 3. Live 2,000-Ciphertext Regev + Centered-Junta Verification & Exact Leftover Hash Lemma Proof
- Formalized the exact Leftover Hash Lemma exponent (`lhl_exponent_bound`, `[propext]`-only: $q^{n+1} 2^{2n} \le 2^{(n+1)\ell + 2n}$).
- Verified live exact-$\mathbb{Z}$ Regev encryption and centered-rounding decryption at $(n=36, q=1296, M=120, J=4)$ at BOTH the exact threshold $B_{\min} = 8(J+1) = 40$ and power-of-two $B^* = 64$ (vs. paper's $B = 256$): **`2000/2000`** exact decryptions, every ciphertext strictly below the $(J+1)/(2B) = 1/16$ centered rounding ceiling!

---

## Reproduction

```powershell
python -W error contributions/2026-12-01_lwe_junta_hardness_centered_rounding_sharp/src/verify_lwe_junta_hardness_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_lwe_junta_hardness_centered_rounding_sharp/lean/LWEJuntaHardnessSharp.lean
```
