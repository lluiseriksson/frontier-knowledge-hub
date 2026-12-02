# Low-Precision Floating-Point Standards (IEEE 754, OCP MX, IEEE P3109): Exact Bit-Budget Conservation, P3109 Magnitude Balance, MXFP4 Error Bounds, and Sidebar 1 Zero-Margin Repair

## Original Author Attribution & Provenance

- **Source paper:** Guy Lemieux & Michael L. Overton, *"The Rise of Low Precision Floating Point"*, [arXiv:2611.00301](https://arxiv.org/abs/2611.00301) (2026).
- **Original authors' core contributions (strictly credited to Lemieux & Overton):**
  - Historical and architectural synthesis of IEEE 754 (`binary16/32/64`), `bfloat16`, `tensorfloat32`, OCP `OFP8`/`MX` (`MXFP4/6/8`), NVIDIA `NVFP4`, and the emerging IEEE P3109 parameterized family (`Binary{k}p{p}{s|u}{e|f}`).
  - Bit-level comparison (Table 2) of special-value encodings, P3109's even exponent bias $\beta = 2^{w-1}$ balancing magnitudes around $1.0$ with half-magnitude scaling relative to OCP, exact $2m$-bit FMA product width, and Sidebar 1's 4-bit Fibonacci neural network (`eqn:hiP`, `eqn:loP`).

## Our Formally Verified Exact Bit-Level Theorems & Sidebar 1 Margin Discovery (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal IEEE 754 Bitstring Partition Conservation (`ieee754_bitstring_partition_all_kw`):**
   Proved for **all** exponent widths $w \ge 2$ and stored significand widths $m \ge 0$ that normals $2(2^w - 2)2^m$, subnormals $2(2^m - 1)$, signed zeros ($2$), infinities ($2$), and NaNs $2(2^m - 1)$ partition **exactly** $2^{w+m+1} = 2^k$ bitstrings.
2. **Universal IEEE P3109 Magnitude Balance & Half-Magnitude Scaling (`p3109_signed_balance_and_bit_budget_all_k`, `p3109_vs_ocp_half_magnitude_bias_shift`):**
   Proved for **all** $k \ge 3$ that placing $+1.0$ at index $2^{k-2}$ yields:
   - **Exact 1-to-1 balance** in signed finite formats (`sf`): $2^{k-2} - 1$ positive finite values strictly below $1.0$ and $2^{k-2} - 1$ strictly above $1.0$;
   - $2^{k-2} - 1$ below $1.0$ and $2^{k-2} - 2$ finite above $1.0$ (reserving $+\infty$) in signed extended formats (`se`), with total $1 (+0) + 1 (\mathrm{NaN}) + 2(2^{k-1}-1) = 2^k$;
   - Exact factor-of-$1/2$ scaling vs OCP across every shared normal binade from $\beta_{\mathrm{P3109}} = 2^{w-1} = \beta_{\mathrm{OCP}} + 1$.
3. **Complete MXFP4/NVFP4 Enumeration & Sharp Relative Rounding Errors (`mxfp4_values_and_sharp_rel_errors`):**
   Certified axiom-free in Lean all 16 bitstrings $\{\pm 0, \pm 1/2, \pm 1, \pm 3/2, \pm 2, \pm 3, \pm 4, \pm 6\}$ and proved the sharp worst-case round-to-nearest relative errors: **$1/5$** on the normal range $[1, 6]$ (attained at midpoints $5/4, 5/2, 5$) and **$1/3$** on the subnormal bridge $[1/2, 1]$ (attained at $3/4$).
4. **Universal FMA $2m$-Bit Significand Product Theorem (`fma_2m_significand_product_bounds`):**
   Proved for **all** $m \in \mathbb{N}$ and $a, b < 2^m$ that $(2^m + a)(2^m + b) \in [2^{2m}, 4 \cdot 2^{2m})$, certifying exact dyadic representation with $2m$ stored significand bits.
5. **Sidebar 1 16/16 Certification, Zero-Margin Discovery & Exact MXFP4 Repair (`sidebar1_fibonacci_4bit_nn_audit_and_repair`):**
   - Verified 16/16 exact classification for BOTH `eq. (eqn:hiP)` (`binary32` rounded to 4 decimals) and `eq. (eqn:loP)` (4-bit `MXFP4`).
   - **Author-notifiable finding:** In `eq. (eqn:loP)`, **5 of the 9 non-Fibonacci inputs** ($x \in \{4, 7, 9, 10, 12\}$) evaluate to **exact zero decision margin** ($f_1(x) = 0$), relying solely on the strict inequality $f_1(x) > 0$ so any positive rounding perturbation causes misclassification.
   - **Exact 4-bit MXFP4 repair:** Changing only $b_1 = 1.0 \to 0.5$ (still an exact `MXFP4/NVFP4` value!) preserves 16/16 exact accuracy while upgrading **every single one of the 16 inputs** to strict symmetric margin $|f_1(x)| \ge 1/2$ (certified axiom-free in Lean!).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_low_precision_fp_p3109_sharp.py`](src/verify_low_precision_fp_p3109_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 1902ed4aac83f5ea`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/LowPrecisionFPP3109Sharp.lean`](lean/LowPrecisionFPP3109Sharp.lean) — 6 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`2` axiom-free).
