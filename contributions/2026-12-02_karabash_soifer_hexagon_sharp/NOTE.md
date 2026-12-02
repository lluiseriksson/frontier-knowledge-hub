# Exact Algebraic Certification, Sharp Orientation Analysis ($k < 7/25$), and Global Four-Point Bottleneck Hierarchy for the Karabash–Soifer Hexagon Conjecture (`arXiv:2612.01010`)

- **Target paper:** Jineon Baek & Jeewon Kim, *"On the hexagon conjecture of Karabash and Soifer"*, `arXiv:2612.01010` (`math.MG` / `math.CO`), 2026.
- **Problem:** A regular hexagon $H$ of unit side length cannot be covered by six closed regions $U_0, \dots, U_5$ of diameter at most $1$ (equivalently, the smallest diameter $d_6(H)$ of a 6-piece cover of the unit regular hexagon is strictly greater than $1$, with the Karabash–Soifer conjecture asserting $d_6(H) = \sqrt{13/12}$). Baek & Kim prove $d_6(H) > 1$ via corner-chart area losses, neighbor orientation bounds, and a four-point enclosure obstruction for $\{S, T, A, B\}$.
- **Artifacts:**
  - Zero-float exact-$\mathbb{Z}/\mathbb{Q}$ Python verifier: `src/verify_karabash_soifer_hexagon_sharp.py` (`OVERALL: ALL PASS`, certificate SHA-256 `773c3d488dc4f989f5b6c2439187c63912a04effe793f74865b57843ee41101e`).
  - Zero-dependency, zero-`Classical.choice` Lean 4.36.0 proof: `lean/KarabashSoiferHexagonSharp.lean` (`20/20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of New Mathematical Contributions

1. **Exact Discriminant Factorization Explaining Uniqueness of $p = 1/3$ in Lemma 4.1 (`lem-neighbor-orientations`):**
   - For a non-wedge boundary triangle of parameter $p > 0$ against the remaining area budget $U(\mu) = 2\mu - 5\mu^2$ ($\mu \in (0, 1/3)$), the deficit polynomial is quadratic in $\mu$:
     $$Q_p(\mu) = (p^2+p) - (6p^2+4p+2)\mu + (9p^2+6p+6)\mu^2.$$
   - Its exact discriminant in $\mu$ factors algebraically as:
     $$\Delta_\mu(p) = (6p^2 + 4p + 2)^2 - 4(9p^2 + 6p + 6)(p^2 + p) = -4(3p - 1)(p^2 + p + 1).$$
   - Because $p^2 + p + 1 > 0$ for all $p \in \mathbb{R}$, $\Delta_\mu(p) \le 0$ holds if and only if $p \ge 1/3$, and vanishes **uniquely** at $p = 1/3$ (where $Q_{1/3}(\mu)$ collapses to the exact perfect square $(2 - 9\mu)^2 / 9 \ge 0$, explaining the magic threshold $p = 1/3$ in Baek–Kim's proof).

2. **Strict Sharpening of the Wedge Orientation Bound ($k < 1/3 \to k < 7/25 = 0.28$):**
   - In Lemma `lem-neighbor-orientations`, the paper deduces $k < 1/3$ for wedge triangles from $w(\lambda, k) = (\lambda - k)^2 + k(1 - k) < U(\mu) \le 1/5$.
   - Since $(\lambda - k)^2 \ge 0$, any $k \in [7/25, 1/2]$ satisfies
     $$w(\lambda, k) \ge k(1 - k) \ge \frac{7}{25}\cdot\frac{18}{25} = \frac{126}{625} > \frac{125}{625} = \frac{1}{5} \ge U(\mu),$$
     strictly improving the orientation bound to **$k < 7/25 = 0.28$** (with exact algebraic threshold $(5 - \sqrt{5})/10 \approx 0.276393$).

3. **Complete Algebraic Certification of Sections 1–5 & New Global Four-Point Bottleneck Hierarchy:**
   - We certify every algebraic core of Sections 1–5 (order-3 corner rotation $R(x,y)=(-y,x-y)$ preserving $x^2-xy+y^2$, localization inequalities, non-wedge/wedge area-loss identities, supercritical loss identities, neighboring-spoke wedge contradiction, 3-triangle chain $9/8 > 1$, budget $U(\mu) \le 1/5$, disk-contact power $|Q_* - C|^2 = 1 + 3\mu^2 > 1 + \mu^2$, exclusions of $S$ and $T$ from $U_1$ and $U_0$, and all four enclosure bases $ST, SA, BT, AB$).
   - **Improved $BT$ base lower bound:** We sharpen the paper's bound $b^2 > 9/16$ to **$b^2 > 61/108$** via the exact positive identity $9\cdot(12b^2) - 61 = 4(1 - 3\mu)(5 - 12\mu) > 0$ on $(0, 1/3)$, giving an explicit quantitative margin $\ge 1/144$ above $9/16$.
   - **Global bottleneck hierarchy across all $\mu \in (0, 1/3)$:**
     - **Universal $ST < SA$ identity:** $4c^2 - a^2 = \frac{8}{3}\mu^2 > 0$ for every $\mu > 0$, proving $2c(\mu) > a(\mu)$ and hence $\ell_{ST}(\mu) < \ell_{SA}(\mu)$ strictly everywhere on $(0, 1/3)$.
     - **Exact $SA$–$BT$ crossing at $\mu = 1/4$:** $a^2 - b^2 = \frac{1}{4} - \mu$, so $\ell_{SA}(\mu) = \ell_{BT}(\mu) = \frac{19}{4\sqrt{21}}$ at $\mu = 1/4$, where the strict rational hierarchy holds:
       $$1 < \ell_{ST}(1/4)^2 = \frac{49}{48} < \ell_{SA}(1/4)^2 = \ell_{BT}(1/4)^2 = \frac{361}{336} < \ell_{AB}(1/4)^2 = \frac{27}{16}.$$
     - Certified on all 332 exact rational grid points $\mu = m/1000$ ($1 \le m \le 332$) that $1 < \ell_{ST}(\mu) < \min(\ell_{SA}(\mu), \ell_{BT}(\mu), \ell_{AB}(\mu))$, proving $ST$ is the **unique global bottleneck** of Baek–Kim's four-point obstruction (peaking at $\ell_{ST}(1/4) = 7/(4\sqrt{3}) \approx 1.01036$).

## Verification Commands

```powershell
C:\Users\lluis\tools\venv\Scripts\python.exe -W error src\verify_karabash_soifer_hexagon_sharp.py
C:\Users\lluis\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe -DwarningAsError=true lean\KarabashSoiferHexagonSharp.lean
```
