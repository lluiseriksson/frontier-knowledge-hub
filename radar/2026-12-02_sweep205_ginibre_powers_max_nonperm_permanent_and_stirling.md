# Radar Sweep #205: Sharp Non-Permutation Permanent Bounds, Exponential $k=1$ Upgrade, Discrete vdW Surpluses & Stirling Expansion for Ginibre Powers (`arXiv:2611.41087`)

- **Date:** 2026-12-02 (MSI `knowledge-scout`, Wave K)
- **Target:** Mariia Seleznova & Nina Dörnemann, `arXiv:2611.41087v1`
- **Contribution:** `contributions/2026-12-02_ginibre-powers-max-nonperm-permanent-k1-exponential-upgrade-discrete-vdw-and-stirling/`
- **Highlights:** Sharp upper bound `perm(D) <= ((M-1)^2 + 1) M^{p-2}` (`R_{k,n}^{(p)} <= (1/p!)(1 - 2k/(k+1)^2) q_{k+1,n}^{(p)}`, halving `k=1` upper bound); exact exponential `k=1` lower-bound upgrade `1/(2^{p-1} p!) > 1/p^p` for all `p >= 3` (`5.38x` at `p=10`); exact finite-`k` bridge identities at `p=2` (`R_{1,n}^{(2)} = (1/4)q_{2,n}^{(2)} = 1/n^2`, `R_{2,n}^{(2)} = (5/18)q_{3,n}^{(2)}`); exact discrete van der Waerden surpluses when `p nmid M` (`p=2` odd `M`: `+1/(2M^2)`; `p=3` circulants: `9*perm - 2*M^3 = 3M +- 4 > 0`); and exact unsigned-Stirling polynomial expansion of `E[Z_{k,n}] = E[Y_{k+1,n}]` with universal `n^{-2}` coefficient `C(k+2, 4)`.
- **Verification:** Pure-Q Python (`0.17s`, `AST 0/0/0`, `SHA256-16: 091cc5ddf9b3e38c`) + 7/7 Lean 4.36.0 (`0 Classical.choice`, `3.19s`).
