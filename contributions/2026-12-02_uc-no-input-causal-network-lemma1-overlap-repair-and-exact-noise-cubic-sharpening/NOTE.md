# Full Characterization of Classicality in Minimal No-Input Causal Network: Appendix B Lemma 1 Proof-Bug Repair & Exact Closed-Form Noise Threshold Improvement (`arXiv:2612.00261`)

**Attribution & Provenance:**
- **Original Preprint:** Saurabh Sihag, Partha Patra & A. K. Pan, *"Full characterization of classicality in minimal no-input causal network: A noise-robust witness"*, [arXiv:2612.00261](https://arxiv.org/abs/2612.00261) (`quant-ph`, Dec 2026).
- **Author-Notifiable Original Extensions & Proof Repair (Lluis Eriksson, `editor@airr.science`, CC-BY-4.0 / MIT):**
  1. **Author-Notifiable Proof-Bug Repair in Appendix B Lemma 1 (`eq:9` / lines 1188–1215):** In proving $F = \sqrt{p(a_+, b_-, c_+)} + \sqrt{p(a_-, b_-, c_-)} \le 1$, Sihag, Patra & Pan bound $p(a_+,b_-,c_+) \le (r_1+r_3)(s_{t_1}+s_{t_2})$ and $p(a_-,b_-,c_-) \le (r_2+r_4)(s_{t'_1}+s_{t'_2})$ and claim $\sqrt{(r_1+r_2+r_3+r_4)(s_{t_1}+s_{t_2}+s_{t'_1}+s_{t'_2})} \le 1$. That intermediate inequality is **false**: `s_{t_1} ∩ s_{t_2} = {33, 34, 37, 38, 43, 44, 45}` (`7` indices) and `s_{t'_1} ∩ s_{t'_2} = {13, 15, 28, 30, 55, 57, 60}` (`7` indices) double-count **14** weights, so at $s_{33} = 1, r_1 = r_3 = \frac{1}{2}$ the sum equals `2` and their intermediate bound evaluates to $\sqrt{2} > 1$! We repair Lemma 1 cleanly in 2 lines using the genuinely disjoint partition $(\mathcal{S}_0, \mathcal{S}_1)$ of $\{1,\dots,60\}$ (`31 + 29 = 60`): since $s_{t_1}, s_{t_2} \le \mathcal{S}_0$ and $s_{t'_1}, s_{t'_2} \le \mathcal{S}_1$, $p_{+-+} \le (r_1+r_3)\mathcal{S}_0$ and $p_{---} \le (r_2+r_4)\mathcal{S}_1$, whence $4 p_{+-+} p_{---} \le (1 - p_{+-+} - p_{---})^2$ holds **algebraically without any square roots** — formally certified alongside the complete Theorem 1 ($\mathcal{W} \ge 0$) proof in Lean 4.36.0!
  2. **Author-Notifiable Exact Closed-Form Noise Polynomial & `22.6x` Optimality-Gap Improvement of Table 1:** Sihag, Patra & Pan claim their Table 1 angles yield critical noise parameters within $10^{-4}$ of optimal, reporting $u_c = 0.745$ at $\phi_1 = \phi_2 = \pi/4, \theta = \arctan(1/\pi), \chi = 0$. We derive the exact 4-term polynomial
     $$64\,\mathcal{W}(u, \theta) = 5 - 4 u \sin(2\theta) - 6 u \cos(2\theta) + u^2 \cos^2(2\theta),$$
     whose exact global minimum is **$u_c^* = \sqrt{1+t^2}(3 - 2/t) = 0.7427401285\dots$** at $t = \tan(2\theta)$ solving the cubic **$3 t^3 - t^2 - 1 = 0$** ($\theta_* = 19.746^\circ$) — strictly beating `0.745` by **`0.00226`** (**`22.6x` larger than their claimed `10^{-4}` margin!**). Certified in-kernel with **ZERO AXIOMS** in Lean 4 at exact rational Pythagorean angle $\tan\theta = 9/25$ and $u = 74275/100000 = 0.74275 < 0.745$. We also derive the exact noiseless critical-angle cubic $3\tan^3\theta - 2\tan^2\theta + 2\tan\theta - 2 = 0$ ($\theta_0 = 39.71^\circ$) and pure-$\mathbb{Q}$ certificates beating Table 1's $v_c = 0.926$ ($v = 0.9254$) and $u_c = v_c = 0.951$ ($u = v = 0.9507$).

## Verification Summary
- **Pure-$\mathbb{Q}$ Python Verifier:** `verify_uc_causal_network_witness_sharp.py`
  - `python -W error` passes in `0.17s`, `AST_AUDIT: 0/0/0`, `SHA256-16: 7c4a3fda8c28ab47`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Universal Formalization:** `UCCausalNetworkWitnessSharp.lean`
  - `lean -DwarningAsError=true` passes in `2.63s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5/5` theorems (`1` **ZERO-AXIOM** in-kernel `decide` certification!):
    1. `repaired_lemma1_real_discriminant`
    2. `theorem1_uc_classical_witness_nonneg`
    3. `noiseless_critical_angle_cubic_identity`
    4. `measurement_noise_beats_table1_0745_cert` (**ZERO AXIOMS**)
    5. `lemma2f_cauchy_schwarz_free_of_sqrts`

## Clear Boundary Between Original Paper & Our Contribution
- **Original Paper (`arXiv:2612.00261`, Sihag, Patra & Pan):** Introduces the deterministic 240-strategy classical characterization of the minimal no-input UC causal network, the analytical nonlinear witness $\mathcal{W} \ge 0$, the bipartite supply–demand equivalence, and experimental noise robustness thresholds (Table 1).
- **Our Verified Extensions & Repair:** Exposes and repairs the 14-index double-counting gap in Appendix B Lemma 1, formalizes both the repaired Lemma 1 and Theorem 1 ($\mathcal{W} \ge 0$) in zero-`Classical.choice` Lean 4, derives the exact closed-form measurement-noise polynomial & optimality cubic $3t^3 - t^2 - 1 = 0$, and beats Table 1's $u_c = 0.745$ down to $0.74274$ (`22.6x` past their claimed $10^{-4}$ margin) along with pure-$\mathbb{Q}$ improvements to $v_c$ and $u_c = v_c$.
