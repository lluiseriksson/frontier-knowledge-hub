# Sweep #319 — Weighted Digit Sums & Generalised Takagi Functions: Prop 4.1 Matrix Repair & JSR=b, Circle-Limit & Composite-Base Fourier (b nmid N) Repairs, and Littlewood Involution (`arXiv:2612.01707`)

- **Date (UTC):** 2026-12-02T13:36:18Z
- **Original author(s):** Michael Coons, Samuel Coyle & Dylan Wood ([arXiv:2612.01707](https://arxiv.org/abs/2612.01707))
- **Contribution:** `contributions/2026-12-02_weighted-digit-sums-takagi-composite-base-fourier-repair-circle-limit-and-3x3-jsr` (#300)
- **Verification:** Python `0/0/0` (`2dfce232d662dbda`), Lean 4.36.0 `6/6` (`0 Classical.choice`, `1` `[propext]`-only)
- **Key verified results:**
  - **Prop 4.1 Matrix Repair & Exact JSR = b:** refutes the spurious rightmost $D_{b_s}$ factor at $n=1, b+1$ (since $w(bn+r)=D_r w(n)$ requires $n\ge 1$), certifies the repaired formula across 2,859 exact $(b,\xi,n)$ triples, and proves $\mathrm{spec}(D_r)=\{b,1,\xi\}$ with common eigenvector $(1,1,0)^T$ ($\mathrm{JSR}=b$).
  - **Prop 4.3 Circle-Limit & Prop 5.4 Composite-Base Fourier Repairs:** repairs $\frac{\exp(2\pi x)+i}{2\pi} \to \frac{i(1-e^{2\pi i x})}{2\pi}$ over $\mathbb{Q}[i]$; proves by exact summation by parts on $\mathbb{Z}/b\mathbb{Z}$ that Prop 5.4 requires $|n|=b^m N$ with **$b \nmid N$** (NOT $\gcd(b,N)=1$, which omits 20% of Fourier mass at $b=4$, e.g. $c_2=-1/(2\pi^2)\ne 0$).
  - **Sec 5.3 Littlewood Repairs & Exact Maxima:** certifies degree $s-1$, diagonal self-similarity $\mathrm{diag}(2^{-s},(z/2)^s)$ in exact $\mathbb{Q}(\sqrt{5})$ at $z=(\sqrt{5}-1)/2$, positive involutive complement $m=3\cdot 2^s-1-n$ (repairing negative $2^s-1-n$), and odd/even maxima $(b+1)/4$, $b(b+2)/(4(b+1))$.
