# 3-Orbit Eisenstein Periodic Uniformly Distributed Planar Sets ($\mathbb{Z}[\omega]/7\mathbb{Z}$), 10.7x Angular-Gap Constant Crush ($9\alpha+21\delta$), Sharp Radial Threshold ($\varepsilon \le 1/9$), and 2x Nonatomic Sharpness Constant for `arXiv:2612.00068`

- **Target paper:** Thang Pham, The Dung Tran & Chun-Yen Shen, *"When does an $n$-point set look like a regular $n$-gon?"*, `arXiv:2612.00068` (`math.MG` / `math.CO`), 2026.
- **Artifacts:**
  - Zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier: `src/verify_circular_stability_regular_ngon_sharp.py` (`OVERALL: ALL PASS`, certificate SHA-256 `81529840e6f7f0cc58005cdfce0ca004234cd03381b2e4af25fc45191941c993`).
  - Zero-dependency, zero-`Classical.choice` Lean 4.36.0 proof: `lean/CircularStabilityRegularNgonSharp.lean` (`20/20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of New Mathematical Contributions

1. **New 3-Orbit Nonhomogeneous Uniformly Distributed Planar Lattice Family on $\mathbb{Z}[\omega]/7\mathbb{Z}$ (Strengthening Proposition 1.4 / Section 3):**
   - Pham–Tran–Shen answer Kirchheim–Preiss (`[KP, Remark 2.5]`) and Laurain–Petrache (`[LP, Question 2(2)]`) via $h_5(i,j)=i+2j \pmod 5$ on $\mathbb{Z}^2$ with $P_5 = h_5^{-1}(\{0,1,2\})$, which has **2** Euclidean isometry orbits (the maximum achievable in $\mathbb{Z}^2/5\mathbb{Z}$).
   - We extend the method to the **Eisenstein triangular lattice $\mathbb{Z}[\omega]$** ($\omega = e^{2\pi i/3}$, squared norm $a^2 - ab + b^2$) via $h_7(a + b\omega) = a + 2b \pmod 7$:
     - The $60^\circ$ rotation $R_{60}(a,b) = (b, b-a)$ preserves $a^2 - ab + b^2$ identically, has exact order $6$, and satisfies $h_7(R_{60}(a,b)) \equiv 5\,h_7(a,b) \pmod 7$.
     - Because $5$ is a primitive root modulo $7$ ($5^1,\dots,5^6 \equiv 5,4,6,2,3,1$), **every one of the $127$ nonempty subsets $S \subseteq \mathbb{Z}/7\mathbb{Z}$** produces a periodic uniformly distributed planar set $P_S = h_7^{-1}(S)$ for **every Euclidean radius $R \ge 0$**:
       $$|P_S \cap \overline{B}(p, R)| = |\overline{B}(0, R) \cap \ker h_7| + (|S| - 1)\,|\overline{B}(0, R) \cap h_7^{-1}(1)|.$$
     - For **$S = \{0, 1, 2, 3, 4\} \subset \mathbb{Z}/7\mathbb{Z}$** (5 cosets of $\ker h_7$, exact coloring matrix $\begin{pmatrix}1 & 5\\ 2 & 4\end{pmatrix}$), every point has 4 unit neighbors and 2 missing unit neighbors, whose pairwise Euclidean squared distance separates $P_S$ into **THREE STRICTLY DISTINCT EUCLIDEAN ISOMETRY ORBITS**:
       - $s \in \{1, 3\}$: squared distance $1$ ($60^\circ$ gap),
       - $s \in \{0, 4\}$: squared distance $3$ ($120^\circ$ gap),
       - $s = 2$: squared distance $4$ ($180^\circ$ gap).
     - We also certify exact shell-by-shell uniformity up to $R^2 \le 200$ on both $\mathbb{Z}^2/5\mathbb{Z}$ and $\mathbb{Z}[\omega]/7\mathbb{Z}$, audit $\mathbb{Z}^2/13\mathbb{Z}$ ($0$ uniform subsets for $|S|\in\{3,5,6\}$, all $12$ for $|S|\in\{2,4\}$ homogeneous), and prove uniqueness of the transitive split primes ($p - 1 = 4 \implies p = 5$ in $\mathbb{Z}[i]$; $p - 1 = 6 \implies p = 7$ in $\mathbb{Z}[\omega]$).

2. **10.7x / 7.6x Constant Crush in Lemma 2.4 (`lem:angular-gap`) and `(eq:arc-before-concentration)`:**
   - The paper's proof of Lemma 2.4 yields $\Darc(\lambda) \le 97\alpha(\lambda) + 161\delta$ (and hence $\Darc(\lambda) \le 161\varepsilon + 741 Q(20\varepsilon)$ in `(eq:arc-before-concentration)`).
   - Applying $\lambda((s_*, 2s_*]) = \lambda(I(s_*, s_*)) - \lambda(I(0, s_*)) \le \delta$ directly at scale $g/4 < \pi/2$ (eliminating the `g/8` halving), covering each symmetric-difference arc of length $\le g/2$ by **2** balls of radius $g/4$ (instead of 8 balls of radius $g/8$), and using $|x - y| \le \max(x, y)$ for nonnegative masses crushes Lemma 2.4 to:
     $$\Darc(\lambda) \le \mathbf{9\alpha(\lambda) + 21\delta}, \qquad \Darc(\lambda) \le \mathbf{21\varepsilon + 93 Q(20\varepsilon)}$$
     (`10.7x` improvement on $\alpha$, `7.6x` on $\delta$, `7.97x` on $Q(20\varepsilon)$).

3. **Nearly 2x Sharper Threshold in Lemma 2.1 (`lem:radial`) & Exact 2x Sharper Section 5 Nonatomic Constant:**
   - **Lemma 2.1:** The exact condition $\sqrt{1/4 - \varepsilon} + \sqrt{1/4 - 2\varepsilon} \ge 1/2$ is equivalent to $16\varepsilon^2 + 24\varepsilon - 3 \le 0$, i.e. $\varepsilon \le \frac{2\sqrt{3}-3}{4} \approx 0.116025$, sharpening the paper's threshold from $\varepsilon \le \frac{1}{16}$ (`0.0625`) to **$\varepsilon \le \frac{1}{9}$** (`0.1111...`, and `116/1000`).
   - **Section 5 Nonatomic Sharpness:** For $\mu = (1 + \eta\cos(2\theta))\,\sigma_{1/2}$ ($\varepsilon(\mu) = \eta/\pi$), the optimal transport map on $C_{1/2}$ yields the **exact closed form** $W_\infty(\mu, \sigma_{1/2}) = \sin(\frac{\eta}{4}) = \sin(\frac{\pi}{4}\varepsilon(\mu)) \sim \mathbf{\frac{\pi}{4}\varepsilon(\mu)}$, **doubling** the paper's 4-Lipschitz lower bound $\frac{\pi}{8}\varepsilon(\mu)$ (and certified rigorously for all $0 < \eta < 1/2$ via the exact polynomial lower bound $\sin(x) \ge x - x^3/6$).

4. **Algebraic Certification of Lemma 2.3, Section 4 Higher-Dimensional Obstruction, and Section 5 Polygon Bound:**
   - Certifies the 2D polarization identity and exact $(8|\mathcal{P}|+1)$ width factor in Lemma 2.3, extends the validity of the Section 4 double-$m$-gon obstruction to every $m \ge 3$ ($3m^2 > 16$), and certifies the $k=0$ polygon matching lower bound algebra.

## Verification Commands

```powershell
C:\Users\lluis\tools\venv\Scripts\python.exe -W error src\verify_circular_stability_regular_ngon_sharp.py
C:\Users\lluis\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe -DwarningAsError=true lean\CircularStabilityRegularNgonSharp.lean
```
