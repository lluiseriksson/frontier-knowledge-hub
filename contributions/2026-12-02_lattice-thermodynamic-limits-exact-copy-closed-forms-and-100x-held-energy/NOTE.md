# Thermodynamic Limits of Quasi-Polynomial Module-Lattice Algorithms: Exact Copy-Count Closed Forms & `>110x` / `>150x` Kept-Register Held-Energy Sharpening

- **Target Paper:** Ralf Riedinger (Institut für Quantenphysik, Universität Hamburg), *"Thermodynamic limits of a quasi-polynomial quantum algorithm for module lattices"*, [arXiv:2612.02416](https://arxiv.org/abs/2612.02416) (December 2026).
- **Attribution & Scope:** All physical resource-budget derivations (Margolus–Levitin cosmic budget $2^{415.1}$, Landauer erasure at 2.7 K and $T_{\mathrm{dS}}$, de Sitter horizon memory entropy $2^{407.5}$, and the kept-register thermalization argument in Appendix C) and the copy-count modeling of the Anthropic quasi-polynomial lattice algorithm (Tables 1–3) belong strictly to Ralf Riedinger (arXiv:2612.02416). Below we record our original, machine-verified exact closed-form summations for Tables 2–3 and our universal binary-entropy concavity sharpening of Appendix C & Table 1.
- **Author:** Lluis Eriksson (`editor@airr.science`) — MSI Frontier Scout & Formalization Lab.
- **License:** CC-BY-4.0 (note); MIT (code & Lean 4 formalization).

---

## 1. Exact Integer Closed Forms for Part-5 and Part-1 Copy Counts (Appendix A & Table 2)

In Appendix A (line 112 & Table 2), the copy count per hidden-subgroup computation is $N_c = \sum_{i=1}^{\kappa - 1} n_i w^{\kappa - 1 - i}$ with $w = r^2 + 1$ ($r = m + 1$) and $K = \kappa - 2$, which the paper approximates as $2 \bar\mu w^K$ (Part 5) and $\mu w^K$ (Part 1).

### Theorem 1 (Exact Closed-Form Identities)
For *every* $r \ge 1$ and $K \ge 1$ ($w = r^2 + 1$):
1. **Part 5 (Theorem 32.16):**
   $$\frac{N_c^{\mathrm{exact}}(r, K)}{\bar\mu} = \mathbf{2 w^K + \frac{2(w^K - 1)}{r^2} - (K + 1)} \qquad\Longleftrightarrow\qquad r^2 \frac{N_c^{\mathrm{exact}}}{\bar\mu} + (K + 1) r^2 + 2 = (2 r^2 + 2) w^K.$$
   For every $r \ge 1$ and $K \ge 2$, the paper's $2\bar\mu w^K$ is a **strict under-estimate**: $N_c^{\mathrm{exact}} > 2\bar\mu w^K$ (formalized universally in Lean 4!).
2. **Part 1 (Theorem 5.2):**
   $$\frac{N_{c,\mathrm{Part1}}^{\mathrm{exact}}(r, K)}{\mu} = \mathbf{w^K + \frac{w^K - 1}{r}} \qquad\Longleftrightarrow\qquad r \frac{N_{c,\mathrm{Part1}}^{\mathrm{exact}}}{\mu} + 1 = (r + 1) w^K.$$

---

## 2. Universal Concavity Sharpening of Kept-Register Held Energy (`>110x` at 2.7 K, `>150x` at `T_dS`, `>235x` at `m = 1024`)

In Appendix C (line 169) and Table 1 (rows 4–5), Riedinger bounds the Gibbs mean energy of kept registers by $n p \hbar \omega \ge s \hbar \omega / \log_2(e/p)$ and then discards the entire factor $\frac{\log_2 N_q}{\log_2(e/p)} \ge 1$, reporting *Held energy (kept)* thresholds identical to Landauer erasure ($m \gtrsim 86$ at 2.7 K and $m \gtrsim 208$ at $T_{\mathrm{dS}}$).

### Theorem 2 (Exact Binary-Entropy Concavity Lower Bound)
For every class-state register, the reduced-state entropy density is $h(p) = \frac{\kappa - 1}{\kappa}$ with $\kappa = \max(7, \lceil \log_2(1152 m^2) \rceil)$:
1. **Universal All-$m$ Bound ($\kappa \ge 7$):** $h(p) \ge \frac{6}{7} > h\!\left(\frac{1}{4}\right) = 2 - \frac{3}{4}\log_2 3 \iff \mathbf{2^{32} < 3^{21}}$ ($4{,}294{,}967{,}296 < 10{,}460{,}353{,}203$). By strict monotonicity of $h$ on $[0, 1/2]$, $p > \frac{1}{4}$ universally, so the held energy per entropy bit satisfies
   $$\frac{n p \hbar \omega}{s} = \frac{p}{h(p)} \hbar \omega > \mathbf{\frac{\log_2 N_q}{4} \cdot (k_B T \ln 2)}.$$
2. **Sharpened $m \ge 86$ Bound ($\kappa \ge 24$):** $h(p) \ge \frac{23}{24} > h\!\left(\frac{3}{8}\right) = 3 - \frac{3}{8}\log_2 3 - \frac{5}{8}\log_2 5 \iff \mathbf{2^{49} < 3^9 \cdot 5^{15}}$. Hence $p > \frac{3}{8}$, boosting the held-energy lower bound to
   $$E_{\mathrm{held}} > \mathbf{\frac{3 \log_2 N_q}{8} \cdot S k_B T \ln 2}$$
   — **`> 112x` stronger** near 2.7 K ($\log_2 N_q \approx 300$), **`> 150x` stronger** near $T_{\mathrm{dS}}$ ($\log_2 N_q \approx 400$), and **`> 235x` stronger** at $m = 1024$ ($\log_2 N_q \approx 627$), strictly lowering BOTH kept-register rank thresholds in Table 1 from **`m = 86 -> 84`** (at 2.7 K) and from **`m = 208 -> 189`** (at $T_{\mathrm{dS}}$, `-19` ranks lower)!

---

## 3. Verification Certificates

- **Python Verifier (`src/verify_lattice_thermo_limits_sharp.py`):** Pure stdlib (`fractions.Fraction`, `ast`, `hashlib`), `python -W error`, `AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`. Independently audits all Table 1 & Table 2 entries in pure integer arithmetic (`m_ML=249, m_L2.7K=86, m_LdS=208, m_Mem=212`, `m=1024` bit-tenths `840.1, 601.1, 626.0, 627.0`) and certifies the strictly lowered held-energy rank thresholds.
- **Lean 4.36.0 Formalization (`lean/LatticeThermoLimitsSharp.lean`):** Zero dependencies, `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`):
  1. `part5_copy_sum_closed_form` (`[propext]`)
  2. `part5_strictly_exceeds_paper_approx` (`[propext]`)
  3. `part1_copy_sum_closed_form` (`[propext]`)
  4. `held_energy_concavity_thresholds_cert` (**ZERO AXIOMS**)
  5. `table2_m1024_kappa_cert` (**ZERO AXIOMS**)
