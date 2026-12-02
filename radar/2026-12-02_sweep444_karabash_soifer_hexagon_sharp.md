# Sweep #444 — `arXiv:2612.01010` (On the Hexagon Conjecture of Karabash and Soifer)

- **Contrib:** #427 | **OPP:** `OPP-2026-12-02-473` | **LEM:** `LEM-2026-12-02-14733`
- **Authors:** Jineon Baek & Jeewon Kim (`math.MG` / `math.CO`)
- **Contribution:** `contributions/2026-12-02_karabash_soifer_hexagon_sharp/`
- **Headline Improvements:**
  - **Exact Discriminant Factorization (`lem-neighbor-orientations`):** proves $\Delta_\mu(p) = -4(3p-1)(p^2+p+1)$, demonstrating that $p=1/3$ is the **unique** exact rational optimum for non-wedge neighbor triangles (where $Q_{1/3}(\mu)=(2-9\mu)^2/9$).
  - **Strict Wedge Orientation Sharpening:** tightens the wedge orientation bound from $k < 1/3$ to **$k < 7/25 = 0.28$** (optimal $(5-\sqrt{5})/10 \approx 0.2764$) via $k(1-k) \ge 126/625 > 1/5 \ge U(\mu)$.
  - **Global Four-Point Bottleneck Hierarchy & Improved $BT$ Margin:** certifies all 4 enclosure bases ($ST, SA, BT, AB$), improves $b^2 > 9/16$ to **$b^2 > 61/108$** (margin $> 1/144$), proves the universal identity $4c^2 - a^2 = \frac{8}{3}\mu^2 > 0 \implies \ell_{ST}(\mu) < \ell_{SA}(\mu)$ on $(0,1/3)$, identifies the exact crossing $a^2 - b^2 = \frac{1}{4} - \mu$ at $\mu = 1/4$ ($1 < 49/48 < 361/336 < 27/16$), and certifies $1 < \ell_{ST}(\mu) < \min(\ell_{SA}, \ell_{BT}, \ell_{AB})$ on all 332 exact rational grid points.
  - **Verification:** `verify_karabash_soifer_hexagon_sharp.py` (`python -W error`, 0 floats, `OVERALL: ALL PASS`, SHA-256 `773c3d488dc4f989f5b6c2439187c63912a04effe793f74865b57843ee41101e`) + `KarabashSoiferHexagonSharp.lean` (`20/20` Lean 4.36.0 theorems, `3.90s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — **`1,900 / 1,900` Milestone!**).
