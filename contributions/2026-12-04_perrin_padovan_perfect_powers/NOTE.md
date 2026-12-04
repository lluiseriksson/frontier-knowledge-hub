# Perfect Powers in the Perrin and Padovan Sequences (`arXiv:2612.06222`)

**Source:** Yaya Bagayoko, Moussa Deme, Bernadette Faye, *Perfect powers with bases up to $10^4$ in the Perrin and Padovan sequences*, `arXiv:2612.06222` (`math.NT`).

## Summary of Verified Results & Algebraic Extensions

We independently audit and extend `arXiv:2612.06222` with a pure-stdlib zero-float exact Python verifier ([verify_perrin_padovan_perfect_powers.py](src/verify_perrin_padovan_perfect_powers.py)) and a 20-theorem zero-dependency constructive Lean 4.36.0 formalization ([PerrinPadovanPerfectPowers.lean](lean/PerrinPadovanPerfectPowers.lean), `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).

1. **Exact Cubic-Field Duality & Unit Factorization in $\mathbb{Q}[\alpha]/(\alpha^3 - \alpha - 1)$:**
   - The Padovan Binet numerator $\alpha^2 + \alpha$ is a **unit** in $\mathbb{Z}[\alpha]$ with inverse $\alpha - 1$: $(\alpha^2 + \alpha)(\alpha - 1) = \alpha^3 - \alpha = 1$.
   - Hence the Padovan Binet coefficient $a = \frac{\alpha^2 + \alpha}{3\alpha^2 - 1}$ has exact closed form and inverse
     $$a = \frac{3 + \alpha + 7\alpha^2}{23}, \qquad a^{-1} = (3\alpha^2 - 1)(\alpha - 1) = 4 + 2\alpha - 3\alpha^2,$$
     with $N(a^{-1}) = N(3\alpha^2 - 1) = 23$, $\operatorname{Tr}(a) = 1$, and irreducible minimal polynomial $f(x) = 23x^3 - 23x^2 + 6x - 1$ ($\Delta(f) = -23 \cdot 17^2 = -6647 < 0$, confirming a unique real root $a$).
   - This immediately yields the **exact integer dual bridge laws** between the Perrin sequence $R_n$ and Padovan sequence $P_n$ (proved constructively for all $n \ge 0$ in `T1` and `T2`):
     $$R_n = 4 P_n + 2 P_{n+1} - 3 P_{n+2}, \qquad 23 P_n = 3 R_n + R_{n+1} + 7 R_{n+2}.$$
2. **Zero-Float Proof of the Padovan Binet Error Bounds ($2|b| < \tfrac{1}{2}$ and $\tfrac{1}{2a} < 1$):**
   - Since $N(a) = a b \bar{b} = a |b|^2 = \frac{1}{23}$ and $f$ has a unique real root ($\Delta(f) < 0$), evaluating at rational endpoints gives
     $$f\!\left(\frac{16}{23}\right) = -\frac{113}{529} < 0 < \frac{83}{529} = f\!\left(\frac{17}{23}\right),$$
     which certifies $\frac{16}{23} < a < \frac{17}{23}$, hence $|b|^2 = \frac{1}{23a} < \frac{1}{16} \implies 2|b| < \frac{1}{2}$ and $\frac{1}{2a} < \frac{23}{32} < 1$ without any floating-point arithmetic (`T7`).
3. **Complete 80-Row Table Audit & Unrestricted-Base Exhaustion up to $n \le 2000$:**
   - Every single prime factorization and exponent gcd in Table 1 (`40/40` rows, $R_4 \dots R_{43}$, `0` diffs) and Table 2 (`40/40` rows, $P_6 \dots P_{45}$, `0` diffs) is verified, and both ranges are kernel-certified in Lean 4 (`T13`, `T14`).
   - Extending far beyond the paper's $y \le 10^4$ theorem to test the authors' **unrestricted Conjecture** (Section 4), exact integer root search across ALL $0 \le n \le 2000$ (values up to $2^{812}$, covering arbitrary bases up to $\sim 10^{122}$) confirms **0 perfect powers in $R_n$** and **only the 5 triples** $(6, 2, 2), (9, 3, 2), (11, 2, 4), (11, 4, 2), (15, 7, 2)$ in $P_n$.
4. **100-Digit Exact Verification of Continued-Fraction & Dujella–Pethő Reductions:**
   - Reproduces every digit of the $y = 2$ worked example (`CF[:10] = [0, 2, 2, 6, 1, 1, 1, 2, 1, 13]`, `q_42 = 1814208205674503586`, `q_9 = 5312`, rejection of `q_7 = 281` at step 3, selection of `q_8 = 387` giving $n \le 20$).
   - Confirms why $y = 3480 = R_{29}$ is the universal worst-case bottleneck across $2 \le y \le 10^4$ for **both** sequences: $R_{29} = 3480 \approx \alpha^{29}$ creates an anomalous convergent denominator $q_3 = 98{,}729{,}368$, yielding $M_{\mathrm{final}}^{\text{Perrin}} = 43.5959 < 44$ and $M_{\mathrm{final}}^{\text{Padovan}} = 45.7036 < 46$.

## Artifacts

- Python verifier: `src/verify_perrin_padovan_perfect_powers.py` (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `595f2873b1cf830a9e216d230a831cae9ead4a827240b872a71b6543d552d504`)
- Deterministic certificate: `certificates/perrin_padovan_perfect_powers_cert.json`
- Lean 4.36.0 proof: `lean/PerrinPadovanPerfectPowers.lean` (`20/20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)
