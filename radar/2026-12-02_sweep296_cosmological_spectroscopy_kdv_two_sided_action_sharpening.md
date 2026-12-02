# Sweep #296 — Cosmological Spectroscopy via KdV Invariants: Author-Notifiable Two-Sided Sharpening of $\mathcal{F}(A)$ (`arXiv:2612.00124`)

- **Date (UTC):** 2026-12-02T10:20:49Z
- **Original authors:** Yulia A. Ageeva & Maxim A. Stepanov ([arXiv:2612.00124](https://arxiv.org/abs/2612.00124))
- **Contribution:** `contributions/2026-12-02_cosmological-spectroscopy-kdv-sharp-a6-convexity-lower-and-trapezoid-upper-bounds` (#276)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 7cc7a3a837aa2726`; Lean 4.36.0 `5/5`, `0 Classical.choice`):**
  - **Author-notifiable $O(A^6)$ convexity-duality lower bound:** decomposing $h=h_0+g$ around $h_0(x)=-6Ax(1-x)$ and completing the square against the $L^2$-optimal antiderivative $W_{\mathrm{opt}}'(x)=h_0^3+72/35$ ($W_{\mathrm{opt}}(0)=-9/35$, $4\|W_{\mathrm{opt}}\|_2^2=11124/175175$) proves $\mathcal{F}(A) \ge 12A^2 + \frac{72}{35}A^4 - \frac{11124}{175175}A^6$, strictly beating Ageeva & Stepanov's $12A^2+A^4$ for all $0 < A < \sqrt{185185/11124} \approx 4.0801$ and pinning $\mathcal{F}(1)$ to within `0.45%`.
  - **Author-notifiable large-$A$ trapezoid upper bound (`2.057x` asymptotic sharpening):** ramp width $\delta = 1/(A+2)$ proves $\mathcal{F}(A) \le A^4 + \frac{22}{5}A^3 + O(A^2)$, strictly beating $12A^2 + \frac{72}{35}A^4$ for EVERY integer $A \ge 4$ (universally certified in Lean 4 via an all-positive degree-6 certificate in $t = A-4$), plus Lean 4 SOS proof of the symmetric-duration cubic bound and exact Miura/mKdV polynomial audits.
