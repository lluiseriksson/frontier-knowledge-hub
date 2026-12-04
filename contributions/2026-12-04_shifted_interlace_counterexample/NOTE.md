# arXiv:2612.05747 — Counterexample to Unimodality of the Shifted Vertex-Nullity Interlace Polynomial

- **Paper:** *A Counterexample to the Unimodality of the Shifted Vertex-Nullity Interlace Polynomial* (`arXiv:2612.05747`, `math.CO`, Qingying Deng & Chaoyang Zhang — disproves Arratia–Bollobás–Sorkin Conjecture 57)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #353
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float exact GF(2) brute-force + DP verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Independent Brute-Force Cross-Check of Eq. $\eqref{eq:explicit}$ ($m=n=2, N=14$):**
   - Built $H(2, 2)$ explicitly and computed $\nu(A_H[S])$ across all $2^{14} = 16,384$ induced subgraphs over $\mathbb{F}_2$; confirmed **exact agreement** across every coefficient $c_0 \dots c_{14}$ with formula $\eqref{eq:explicit}$.

2. **Theorem 2 — Explicit Connected Counterexample on $2976$ Vertices ($m=81, n=29$):**
   - Evaluated $\eqref{eq:explicit}$ from scratch in exact integer arithmetic (no companion script in the TeX bundle), reproducing all three Table floors identically:
     $$\lfloor 10^{12} c_3(H)/2^{2976}\rfloor = 87,763,332,120 > \lfloor 10^{12} c_4(H)/2^{2976}\rfloor = 87,660,308,069 < \lfloor 10^{12} c_5(H)/2^{2976}\rfloor = 88,049,150,884,$$
     certifying the strict valley $c_3(H) > c_4(H) < c_5(H)$.

3. **Theorem 1 — Exact Fourier & Cantelli Verification for Random Model on $84$ Vertices:**
   - Implemented exact binomial-suffix Fourier decomposition & alternating-form DP in pure `Fraction` arithmetic, reproducing Table 1 values $\mu_3 \approx 1.315\times 10^{-4}$, $\mu_5 \approx 2.032\times 10^{-4}$, $V_{1,3} \approx 9.253\times 10^{-11}$, $V_{1,5} \approx 4.316\times 10^{-11}$, Cantelli bounds $< 15792/10^6$ and $< 5499/10^6$, connectivity failure $< 36/10^6$, and connected counterexample probability $> 0.9786$.

## Artifacts
- Zero-float Python verifier: [`verify_shifted_interlace.py`](verify_shifted_interlace.py)
- Deterministic JSON certificate: [`cert_shifted_interlace.json`](cert_shifted_interlace.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`ShiftedInterlace.lean`](ShiftedInterlace.lean)
