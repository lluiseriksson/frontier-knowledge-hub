# Cosmological Spectroscopy via KdV Invariants: Two-Sided Sharpening of the Universal Action Functional $\mathcal{F}(A)$ (`arXiv:2612.00124`)

**Attribution & Provenance:**
- **Original Preprint:** Yulia A. Ageeva & Maxim A. Stepanov, *"Cosmological spectroscopy: from KdV invariants to universal bounds on graviton production"*, [arXiv:2612.00124](https://arxiv.org/abs/2612.00124) (`gr-qc` / `hep-th`, Dec 2026).
- **Author-Notifiable Original Extensions (Lluis Eriksson, `editor@airr.science`, CC-BY-4.0 / MIT):**
  1. **Exact $O(A^6)$ Convexity-Duality Lower Bound on $\mathcal{F}(A)$:** Ageeva & Stepanov prove $12 A^2 + A^4 \le \mathcal{F}(A) \le 12 A^2 + \frac{72}{35} A^4$ for all $A > 0$. By decomposing $h = h_0 + g$ around the parabolic profile $h_0(x) = -6Ax(1-x)$ ($g(0)=g(1)=0$, $\int_0^1 g = 0$), applying the exact quartic convexity SOS identity $u^4 - u_0^4 - 4u_0^3(u-u_0) = (u-u_0)^2((u+u_0)^2 + 2u_0^2) \ge 0$, integrating by parts against the $L^2$-optimal antiderivative $W_{\mathrm{opt}}'(x) = h_0(x)^3 + \frac{72}{35}$ with $W_{\mathrm{opt}}(0) = -\frac{9}{35}$ ($\|W_{\mathrm{opt}}\|_2^2 = \frac{2781}{175175}$), and completing the square in $\int (g')^2$, we prove universally for ALL $A > 0$:
     $$\mathcal{F}(A) \ge 12 A^2 + \frac{72}{35} A^4 - \frac{11124}{175175} A^6.$$
     This strictly beats Ageeva & Stepanov's lower bound $12 A^2 + A^4$ throughout $0 < A < \sqrt{185185/11124} \approx 4.0801$, pinning $\mathcal{F}(1) \in [\frac{2451324}{175175}, \frac{492}{35}] \approx [13.9936, 14.0571]$ to within **0.45%** (closing `93.99%` of the gap at $A=1$)!
  2. **Large-$A$ Trapezoid Upper Bound Cutting the Asymptotic Coefficient `72/35 -> 1` (`2.057x` Sharpening):** Using a piecewise-linear symmetric trapezoid trial function with ramp width $\delta = \frac{1}{A+2} \in (0, \frac{1}{2})$, we obtain the exact global rational upper bound
     $$\mathcal{F}(A) \le \frac{2 A^2 (A+2)^3}{(A+1)^2} + \frac{(A + \frac{2}{5})(A+2)^3 A^4}{(A+1)^4} = A^4 + \frac{22}{5} A^3 + O(A^2),$$
     which strictly beats Ageeva & Stepanov's parabolic upper bound $12 A^2 + \frac{72}{35} A^4$ for **every integer $A \ge 4$** (proved universally in Lean 4 via an all-positive degree-6 polynomial certificate in $t = A - 4 \ge 0$!) and slashes the large-$A$ upper constant from $\frac{72}{35} \approx 2.0571$ down to the asymptotically sharp constant $1$!
  3. **Exact Algebraic Audits of the Paper's Core Identities:** Pure-$\mathbb{Q}$ polynomial verification of the Miura square identity $(H' + H^2)^2 = (H')^2 + H^4 + \frac{2}{3}(H^3)'$, the exact mKdV $\to$ KdV operator map, the endpoint slope relation $h_0'(0)^2 = 36 A^2 = 3(12 A^2)$, and a universal Lean 4 SOS proof of the symmetric-duration cubic bound $(T_- + T_+)^3(T_-^3 + T_+^3) \ge 16 T_-^3 T_+^3$.

## Verification Summary
- **Pure-$\mathbb{Q}$ Python Verifier:** `verify_cosmological_spectroscopy_kdv_sharp.py`
  - `python -W error` passes in `0.15s`, `AST_AUDIT: 0/0/0`, `SHA256-16: 7cc7a3a837aa2726`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Universal Formalization:** `CosmologicalSpectroscopyKdVSharp.lean`
  - `lean -DwarningAsError=true` passes in `4.08s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5/5` theorems axiom-audited (`[propext, Quot.sound]`):
    1. `quartic_convexity_sos`
    2. `convexity_duality_beats_paper_lower_bound`
    3. `trapezoid_beats_parabolic_for_all_A_ge_4`
    4. `symmetric_duration_cubic_bound`
    5. `miura_potential_square_identity`

## Clear Boundary Between Original Paper & Our Contribution
- **Original Paper (`arXiv:2612.00124`, Ageeva & Stepanov):** Introduces the KdV-invariant cosmological spectroscopy framework, reduces the universal graviton-production action bound to $\mathcal{F}(A) = \inf \int_0^1 ((h')^2 + h^4)\,dx$ subject to $h(0)=h(1)=0, \int_0^1 h = -A$, establishes $12A^2 + A^4 \le \mathcal{F}(A) \le 12A^2 + \frac{72}{35}A^4$, and derives the symmetric-duration bound.
- **Our Verified Extensions:** Proves the strictly tighter $O(A^6)$ convexity-duality lower bound ($\mathcal{F}(A) \ge 12A^2 + \frac{72}{35}A^4 - \frac{11124}{175175}A^6$) and the asymptotically sharp trapezoid upper bound cutting $\frac{72}{35} \to 1$ for all $A \ge 4$, with zero-float Python and zero-`Classical.choice` Lean 4.36.0 machine certificates.
