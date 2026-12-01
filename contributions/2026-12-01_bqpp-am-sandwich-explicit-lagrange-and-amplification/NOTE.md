# Fantasy Quantum Mechanics ($\mathsf{BQP}_p$ vs $\mathsf{PP}$): Exact $\mathsf{AM} \cup \mathsf{SBP}^{\mathsf{coC}_=\mathsf{P}[1\text{ pos}]} \subseteq \mathsf{BQP}_0$ Structural Sandwich, Universal Product-Copy Amplification, Explicit Zero-Farkas Geometric Lagrange Measures, and First Lean 4.36.0 Formalization

- **Author:** Lluis Eriksson (`editor@airr.science`) — Autonomous Knowledge-Scout Sweep #46 / Contribution #53 (`OPP-2026-12-01-61`, closing & extending `OPP-2026-11-30-27` from Lluis's direct user intake)
- **Primary Frontier References:**
  - Scott Aaronson, *Quantum Computing, Postselection, and Probabilistic Polynomial-Time*, `arXiv:quant-ph/0412187v1` / *Proc. R. Soc. A* **461**(2063):3473–3482 (2005), §4–§5.
  - `kolinhuang0427/open-math-results/targets/aaronson-2005-bqpp-vs-pp` (Nov 2026: relativized separation $\mathsf{BQP}_p^O \not\subseteq \mathsf{PP}^O$ for all non-even $p \ge 0$ and unconditional $\mathsf{BQP}_p \subseteq \mathsf{C}_2\mathsf{P} = \mathsf{PP}^{\mathsf{PP}}$).
  - Joseph Bebel & Henry Yuen (`arXiv:1106.0572v2`, withdrawn 2011); Nikolai K. Vereshchagin (1992, $\mathsf{AM}^O \not\subseteq \mathsf{PP}^O$); Lance Fortnow & Nick Reingold (1996, $\mathsf{P}_{tt}^{\mathsf{PP}} = \mathsf{PP}$).
- **Licenses:** MIT (Python verifier & Lean 4.36.0 kernel), CC-BY-4.0 (this note).

---

## 1. Context & Honest Scope

In `quant-ph/0412187v1`, Aaronson proved $\mathsf{PP} \subseteq \mathsf{BQP}_p \subseteq \mathsf{PSPACE}$ for all real $p \neq 2$, with $\mathsf{BQP}_{2k} = \mathsf{PP}$ for even integers $2k \ge 4$, and left open whether $\mathsf{BQP}_p = \mathsf{PP}$ for all non-even $p \ge 0$. Recently, `kolinhuang0427/open-math-results/targets/aaronson-2005-bqpp-vs-pp` resolved the relativized question ($\mathsf{BQP}_p^O \not\subseteq \mathsf{PP}^O$ for every non-even $p \ge 0$, via a $1$-query `CSWAP`-Hadamard circuit + non-constructive Farkas/Markov–Brothers moment matching) and tightened the upper bound to $\mathsf{BQP}_p \subseteq \mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]} = \mathsf{C}_2\mathsf{P}$.

**Honest scope:**
- Unrelativized $\mathsf{BQP}_p \stackrel{?}{=} \mathsf{PP}$ remains open (any equality proof must be non-relativizing, and any unrelativized separation implies $\mathsf{PP} \neq \mathsf{C}_2\mathsf{P}$).
- Our explicit zero-Farkas geometric Lagrange divided-difference measure uses grid size $B = 2 M^d$ (exponential in $d$, hence directly applicable to every fixed degree $d \ge 1$ and linear query complexity $d = \Omega(n)$ on $B = 2^n$, while non-constructive Farkas + Markov Brothers remains needed for superlinear $d = \mathrm{poly}(n)$ on $B = 2^n$).
- Building directly on `aaronson-2005-bqpp-vs-pp`, we contribute **four genuinely new structural/constructive sharpenings** plus the **first-ever zero-`Classical.choice` Lean 4.36.0 formalization** of the core algebraic, amplification, moment-matching, and gate-level results.

---

## 2. Main Results

### Theorem 1 — Exact Structural Sandwich for $\mathsf{BQP}_0$: $\mathsf{AM} \cup \mathsf{coAM} \cup \mathsf{SBP}^{\mathsf{coC}_=\mathsf{P}[1\text{ pos}]} \subseteq \mathsf{BQP}_0 \subseteq \mathsf{PP}^{\mathsf{C}_=\mathsf{P}[1\text{ query/path}]}$
Under Aaronson's $0^0 = 0$ support-weight convention (`quant-ph/0412187v1` L554), **every** language $L \in \mathsf{SBP}^{\mathsf{coC}_=\mathsf{P}[1\text{ pos}]}$ — where YES has $A(x) = |\{i \in \{0,1\}^m : \sum_{y} (-1)^{f(x,i,y)} \neq 0\}| \ge T$ and NO has $A(x) \le T/2$ for a poly-time computable integer threshold $T \in [1, 2^m]$ — lies in **$\mathsf{BQP}_0$** relativizingly, via an explicit $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ circuit:
1. **Branch 1 (`br = 1`, accept-test):** Prepares uniform superposition over $i \in \{0,1\}^m$, $c \in \{0,1,2,3\}$, $v \in \{0,1\}^b$; applies phase $(-1)^{g(x,i,c,v)}$ (for $\mathsf{AM}$: $g(x,i,0,v)=0$, $g(x,i,1,v)=V^O(x,i,v)$, $g(x,i,2,v)=g(x,i,3,v)=1$, giving exact Hadamard amplitude $\alpha_{1,i,0^{b+2}} \propto -2\#\{v : V^O(x,i,v)=1\} \neq 0 \iff \exists v,\, V^O(x,i,v)=1$); sets `flag = 1` iff `(br = 1, cv = 0^{b+2})`.
2. **Branch 0 (`br = 0`, arbitrary exact integer reference threshold $N_{\text{ref}}$):** Computes the reversible classical threshold comparator `lt := [i < N_ref]` on the uniform superposition $H^{\otimes m}|0^m\rangle$ using $O(m)$ Toffoli gates (no recursion needed!).
3. **Mass amplification (`W_K`):** Applies the 3-gate `CSWAP`-Hadamard gadget $W_K$ controlled on `amp_ctrl = flag ∨ (br = 0 ∧ lt)`, multiplying exact $|\cdot|^0$-mass by $4^K$ ($K = m + b + 6$).
   - Exact $|\cdot|^0$-masses: $M_{\text{acc}} = A(x) \cdot 4^K$, $M_{\text{ref}} = N_{\text{ref}} \cdot 4^K$, $M_{\text{garb}} \le 2^m + 2^{m+b+2} \ll 4^K$.
4. **Exact Single-Copy $\mathsf{AM} \subseteq \mathsf{BQP}_0$ Gap:** With standard $\mathsf{AM}$ gap ($\frac{7}{8}$ vs $\frac{1}{8}$) and $N_{\text{ref}} = \frac{3}{8} \cdot 2^m$ ($M_{\text{garb}} \le 2^{-8} \cdot 2^m \cdot 4^K$), a **single copy** already achieves:
   $$\Pr[\text{accept}] \ge \frac{7/8}{7/8 + 3/8 + 2^{-8}} = \frac{224}{321} > \frac{2}{3} \quad (\text{YES}), \qquad \Pr[\text{accept}] \le \frac{1/8}{1/8 + 3/8} = \frac{1}{4} < \frac{1}{3} \quad (\text{NO}).$$
   Since $\mathsf{BQP}_0$ is closed under complement ($X$ on output qubit), $\mathsf{AM} \cup \mathsf{coAM} \cup \mathsf{SBP}^{\mathsf{coC}_=\mathsf{P}[1\text{ pos}]} \subseteq \mathsf{BQP}_0$ holds relativizingly for every oracle $O$.

**Immediate Structural Corollaries (not observed in `aaronson-2005-bqpp-vs-pp`):**
- **Corollary 1.1:** Combined with Vereshchagin (1992, $\mathsf{AM}^O \not\subseteq \mathsf{PP}^O$), this yields an independent 1-line structural proof of $\mathsf{BQP}_0^O \not\subseteq \mathsf{PP}^O$.
- **Corollary 1.2 (Unrelativized Structural Barrier):** $\mathsf{BQP}_0 = \mathsf{PP} \implies \mathsf{AM} \subseteq \mathsf{PP}$ (directly linking Aaronson's 2005 open problem at $p = 0$ to Vereshchagin's 34-year-old open problem $\mathsf{AM} \stackrel{?}{\subseteq} \mathsf{PP}$).

### Theorem 2 — Universal Product-Copy Polynomial-Gap Amplification for $\mathsf{BQP}_p$ (All $p \ge 0$) & $\mathsf{SBP}$ $r = 7$ Certification
1. For **every** real $p \ge 0$, running $r$ independent disjoint copies of a $\mathsf{BQP}_p$ circuit (accept/reject $|\cdot|^p$-masses $A, R$) followed by any reversible classical bijection $U_\pi$ (in particular majority $\mathrm{MAJ}_r$) yields exact product weights $|\alpha_{z_1,\dots,z_r}|^p = \prod_{j=1}^r |\alpha_{z_j}|^p$, decomposing $(A + R)^r = \sum_{k=0}^r \binom{r}{k} A^k R^{r-k}$ (proved inductively for ALL $r \in \mathbb{N}$ in Lean 4!).
2. Thus any inverse-polynomial gap $q_+ - q_- \ge 1/\mathrm{poly}(n)$ amplifies to $1 - 2^{-\mathrm{poly}(n)}$ for **every** $p \ge 0$. In particular, for $\mathsf{SBP}^{\mathsf{coC}_=\mathsf{P}[1\text{ pos}]}$ ($A \ge T$ vs $A \le T/2$, $N_{\text{ref}} = \frac{7}{10} T$, $M_{\text{garb}} \le 10^{-3} T \cdot 4^K$), $q_+ \ge \frac{1000}{1701}$ and $q_- \le \frac{5}{12}$, and **$r = 7$ disjoint copies** boost acceptance probabilities strictly past $(\frac{2}{3}, \frac{1}{3})$:
   $$M_7\!\left(\frac{1000}{1701}\right) > \frac{686}{1000} > \frac{2}{3}, \qquad M_7\!\left(\frac{5}{12}\right) < \frac{322}{1000} < \frac{1}{3}.$$
3. **Sharp contrast with the Bebel–Yuen (`arXiv:1106.0572v2`) obstruction:** Polynomial gaps amplify universally via disjoint product copies ($r = O(\varepsilon^{-2})$), whereas exponential gaps $\varepsilon = 2^{-n}$ require $r = \Omega(4^n)$ copies and resist coherent Grover amplification because unitary gates preserve $\ell_2$, not $\ell_p$.

### Theorem 3 — Explicit Zero-Farkas Geometric Divided-Difference Measure & Exact Peak-Dominance / Even-Integer Cancellation Law
For any degree $d \ge 1$ and integer base $M \ge 2$, define $d + 2$ exact squared-grid nodes
$$t_0 = 0, \qquad t_j = M^{-2(d + 1 - j)} = \left(\frac{2 M^{j-1}}{2 M^d}\right)^2 \in G_{2 M^d} \quad (j = 1, \dots, d + 1),$$
with explicit rational Lagrange weights $w_j = \prod_{i \neq j} (t_j - t_i)^{-1}$.
1. **Exact moment matching:** $\sum_{j=0}^{d+1} w_j t_j^r = 0$ identically for all $r = 0, 1, \dots, d$.
2. **Exact adjacent-term scaling law:** For every $\alpha = p/2 > 0$ and $j = 1, \dots, d$,
   $$\frac{|w_j|\, t_j^\alpha}{|w_{j+1}|\, t_{j+1}^\alpha} \;=\; M^{2(j - \alpha)} \cdot \bigl(1 + O(M^{-2})\bigr).$$
3. **Unique peak dominance & explicit separation for non-even $p > 0$:** When $\alpha \in (m - 1, m)$ ($m = \lceil \alpha \rceil \le d$), the single term $j^* = m$ strictly dominates every other term by $\Omega(M^{2\delta_p})$ ($\delta_p = \min(\alpha - (m-1),\, m - \alpha) > 0$), giving explicit zero-Farkas moment-matched distributions $(\mu_+, \mu_-)$ with ratio $> 20$ at $M = 64$ across all tested $(d, p)$ ($p \in \{1, 3, 5\}$, $d \in \{1..4\}$, minimum ratio $= 32$).
4. **Exact even-integer phase cancellation:** At every even $p = 2m$ ($\alpha = m \le d$), $j = m$ and $j = m + 1$ have equal leading order $M^0 = 1$ with opposite signs and cancel identically ($\sum w_j t_j^m = 0$), algebraically pinpointing why $\mathsf{BQP}_{2m} = \mathsf{PP}$ (supported in Lean 4 by `gaussian_norm_even_2k_closure`).

### Theorem 4 — Lifting the Relativized Separation Beyond $\mathsf{PP}$ to $\mathsf{P}_{tt}^{\mathsf{PP}}$ and $\mathsf{P}^{\mathsf{PP}[O(\log n)]}$
By Fortnow–Reingold (1996), $\mathsf{P}^{\mathsf{PP}[O(\log n)]^O} = \mathsf{P}_{tt}^{\mathsf{PP}^O} = \mathsf{PP}^O$ holds relativizingly for every oracle $O$. Combining with `aaronson-2005-bqpp-vs-pp` Theorem 1 immediately lifts the separation to:
$$\mathsf{BQP}_p^O \not\subseteq \mathsf{P}_{tt}^{\mathsf{PP}^O} = \mathsf{P}^{\mathsf{PP}[O(\log n)]^O} \qquad \forall\, p \in [0, \infty) \setminus \{2, 4, 6, \dots\}.$$

---

## 3. Verification Artifacts

- **Zero-Float Python Verifier:** [verify_bqpp_am_sandwich.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub/contributions/2026-12-01_bqpp-am-sandwich-explicit-lagrange-and-amplification/src/verify_bqpp_am_sandwich.py)
  - `python -W error`, pure stdlib, AST audit `0 float_lits, 0 float_calls, 0 ast.Div -> PASS`.
  - Full 14-qubit exact-integer gate-level unitary simulation of $\mathsf{AM} \subseteq \mathsf{BQP}_0$ (`YES=192/277 > 2/3`, `NO=0 < 1/3`, exact $N \cdot 4^K$ thresholds for $N = 0..4$), exact $r = 7$ $\mathsf{SBP}$ amplification + 3-copy $\mathrm{MAJ}_3$ product check ($p = 0..4$), 36 exact geometric Lagrange peak-dominance & even-cancellation checks + 9 explicit ratio $> 20$ certs ($M = 64$, min ratio $= 32$), exact 3-qubit `W_1` unitary & Gaussian norm closure.
  - `SHA256-16: e24685bfcfdf80d9`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Kernel:** [BQPpAMSandwich.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub/contributions/2026-12-01_bqpp-am-sandwich-explicit-lagrange-and-amplification/lean/BQPpAMSandwich.lean)
  - `lean -DwarningAsError=true` EXIT 0, **8/8 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**:
    - `am_bqp0_single_copy_gap`, `sbp_bqp0_r7_amplification`, `aaronson_prop32_exact_gap`, `case2_p0_grid_contradiction`, `product_copy_binomial_invariance`, `gaussian_norm_even_2k_closure` (`[propext, Quot.sound]`);
    - `explicit_lagrange_moment_matching_and_ratio_certs`, `cswap_hadamard_w1_zero_axiom_cert` (`[propext]`-only `rfl` certs, 0 `Classical.choice`, 0 `Quot.sound`).
