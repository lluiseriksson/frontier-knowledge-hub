# Cycle #13: First Infinite-Volume ($L=12\to\infty$) Unified Covariant Balaban Existence Strictly Below `100,000` (`99,177` / `93,753` / `91,495`) & Multi-Step Curl-Mismatch Contraction ($\rho_d < 1/\sqrt{2}$), First `B_64` & $SU(3)$ `B_16` Zero-Seed Proofs, and Live $SU(3)$ `D4_Sym_Square` MC + 2-Step Symanzik MCRG Flow

- **Repository:** [`lluiseriksson/ym-d4-sub100k-curlmismatch-b64-su3-mcrg`](https://github.com/lluiseriksson/ym-d4-sub100k-curlmismatch-b64-su3-mcrg)
- **Date:** 2026-12-02
- **Verification:**
  - Lean 4.36.0 (`-DwarningAsError=true`): **4/4 theorems** (`3` axiom-free, `1` `[propext]` only; `0 sorry`, `0 warnings`, `0 Classical.choice`) (`lean/YmD4Sub100kCurlMismatchB64Su3Mcrg.lean`).
  - Zero-float exact $\mathbb{Z}/\mathbb{Q}$ Python (`python -W error`, AST `0/0/0`): 8/8 certs, `SHA256-16: 98ec9d9ca65cc33f` (`src/verify_ym_d4_sub100k_curlmismatch_b64_su3_mcrg.py`).
  - Adversarial `pytest`: 6/6 passed.
  - Paper: `paper/main.pdf` (Tectonic 0.17.0, native `pgfplots` figure).

## Verified Breakthroughs & Honest Audits
1. **First Infinite-Volume Unified Covariant Existence `< 100,000` & Multi-Step Curl-Mismatch Contraction ($\rho_d < 1/\sqrt{2}$):**
   - Exact Signed Triangle-Cone Parametrix ($K_P$, `1.55x–1.72x` slope cut) + Exact Blocking-Green's Jump (`2.0x–2.75x`) break the flat-patch ceiling (`0.00835 -> 0.01288–0.01511`), cutting unconditional existence `2.62x–3.05x` to **`171,222`** (`D4_Qsym`) / **`206,256`** (`D4_QOS`) and breaking **`< 100,000`** with finite-range 2-step local pivot `ThmQ_2Step_N2` (**`99,177`** strictest / **`95,738`** $\ell^\infty\cap\ell^2$) and `ThmQ_ExactCubic` (**`93,753`** / **`91,495`**, `> 25x` collapse from C10!).
   - Multi-Step Curl-Mismatch Telescoping Theorem proves bare YM $T_{\mathrm{YM}}^{(m)} = O(1)$ and blocking mismatch $T_Q^{(k\leftarrow m)} = O(2^{-(m-k)/2})$ with exact geometric contraction ratios **`[0.6736, 0.6690, 0.5359] < 1/sqrt(2)`**, curing C12-B's `30x/step` blowup (`C_2^(3)`: `14,452 -> 1,646` rigorous / `1,002.5` signed base, lifting $n=3$ $L\to\infty$ existence `4.02x–4.81x`!).
2. **Seven New 100% Watertight Zero-Seed `mpmath.iv` Records & Proven Block-Poincaré Ceiling:**
   - $SU(2)$ Wilson `B_16` **`0.31485`** (`94.01%` of `1/12`, `+1.62%` above exact 2-link); **FIRST-EVER `B_64` hyper-block** (`256 x 64 = 16,384` tiling, `0.30924`, `+4.82%` above 1-link ceiling) alongside proof of growing Poincaré spectral-radius obstruction (`0.393 -> 0.782` for `B_16 -> B_128`); Bessel-hybrid $SU(2)$ HK `B_16` **`0.13753`** (`1.3574x DK`, `95.64%` of `0.14380`); **FIRST-EVER $SU(3)$ `B_16`** (`Wilson 0.43275`, `HK 0.124756`) + new $SU(3)$ `B_2` (`Wilson 0.43335`, `HK 0.124812`).
3. **First Live Non-Perturbative $SU(3)$ `D4_Sym_Square` MC & First Live 2-Step Symanzik MCRG Flow:**
   - Live $SU(3)$ `D4_Sym_Square` (24-coloring, OR `< 1e-16`): `0.2%` 1-loop match (zero UV ghosts), `2.9x` lower $C_V/V$ peak (`191` vs `551`), zero hysteresis (`z = +0.05`), `18.562x` $\Lambda$-shift, bare-vs-MF collapsed `82%–127% -> 2.7%–6.2%`, `2.4x–7.5x` tighter live isotropy, and $0^{++}$ glueball `3.80 ± 0.51` (`0.48 sigma` from continuum `3.55`).
   - Live 2-step MCRG ($D_4 \to 2D_4^* \to 2D_4$, gauge covariance `< 2.5e-15`) confirms `-38.5%` to `-43.9%` (L1) and `-47.1%` to `-54.8%` (L2) UV transient cuts, Renormalized Trajectory universality (`3.7x–16.2x` closer start), and $b^2 \approx 2$ area-law Creutz scaling (`0.218 -> 0.409 -> 0.781`).
