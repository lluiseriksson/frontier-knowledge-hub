# Sweep #556 — Cheng & Yu (`arXiv:2612.03094`): 24-Point Spherical 5-Designs on S^3 Sharp

- **Contribution:** `#540` (`contributions/2026-12-03_s3_24pt_5design_classification_sharp/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-579` / `LEM-2026-12-03-14759`
- **Target Paper:** Zhuo Cheng & Deyu Yu, *Classification of 24-point spherical 5-designs on S^3* (`arXiv:2612.03094`)
- **Exact Verifier:** `verify_s3_24pt_5design_classification_sharp.py` (`OVERALL: ALL PASS`, zero floats, SHA-256 `d6529d44ba7775cf73daf3e52560f95604e804062a5f16acba27599c297b32ce`)
- **Lean 4.36.0 Proof:** `S3TwentyFourPt5DesignSharp.lean` (20/20 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Sharp Advances
1. **Exact Spectral-Phase Energy Law ($5 \le k \le 11$):** Proved the exact complementary-phase dictionary $z_{0,m} = +\lambda_0^2 \omega^{2m}, z_{j,m} = -\lambda_j^2 \omega^{2m}$ and sum-of-squares energy formula $E_{f_k}(\mathcal{X}) = E_{f_k}(D_4) + C_k(16 - |p_3|^2/9)$ with exact rational $C_5=0, C_6=1/24, C_7=7/24, C_8=43/36, C_9=15/4, C_{10}=3845/384, C_{11}=3069/128$, giving a 1-line self-contained proof of unique $D_4$ minimization (sharpening CCEK $\S5$ down to $f_6$) and classifying doubling dynamics with Max-to-Min witness $X_{\mathrm{flip}} = \mathcal{X}(1, e^{i\pi/6}, 1, 1)$.
2. **Self-Contained Pythagorean Non-Optimality Witness:** Unique smallest primitive Pythagorean triple $(325, 228, 397)$ yields a rank-4 PSD rational-Gram 24-point code $Z(325/397, 228/397) \subset \mathbb{S}^3$ strictly beating $D_4$ on $f_8$ (margin $-0.5411233$), $f_9$, and $f_{10}$, eliminating BOTH external CCEK citations in Cor. 1.4.
3. **Antipodality Sharpness & Borderline Partial-Pairing Elimination:** Proved $(s+1)e < D$ sharp at $d=2$ for all $s \ge 1$, odd-$e$ nonexistence corollary, and universal partial-pairing elimination at $e=s+2$ whenever $D > (s+1)(s+2)$.
4. **Complete Symbolic Audit:** Exact $\mathbb{Q}[a,b,c,d,e,f]$ verification of $\log F(t)$ in Prop. 4.3, all 126 degree-$\le 5$ moments of $D_4$, Lemma 4.2 primes $5 \le p \le 199$, and 612 pairs of $18\times 18$ Fourier bases.
