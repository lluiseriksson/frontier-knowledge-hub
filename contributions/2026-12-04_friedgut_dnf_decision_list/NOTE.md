# Cycle #415: arXiv:2611.40054 — Optimal $2^{O(K/\varepsilon)}$ Proof of Friedgut's DNF Conjecture

- **Paper:** *On the Proof of Friedgut's DNF Conjecture* ([arXiv:2611.40054](https://arxiv.org/abs/2611.40054), Yuval Filmus & Dor Minzer)
- **Category:** `cs.CC` / `math.CO`
- **Target Score:** `7,260 / 7,260` cumulative constructive Lean 4.36.0 theorems

## 1. Exact Mathematical Claims Audited & Verified
1. **$p$-Biased Fourier Parseval & Generalized Subset Influences (`Facts fact:parseval`, `fact:influence`, `fact:generalized_influences`):**
   - Verified over pure `fractions.Fraction` on `OR3_p1_3` ($p=1/3$, $\mathbb{E}[f^2]=19/27$, $I=16/27$), `DNF2x2_p1_4` ($p=1/4$, $\mathbb{E}[f^2]=31/256$, $I=45/128$), and non-monotone `NonMono_AND_XOR_p1_5` ($p=1/5$, $\mathbb{E}[f^2]=32/125$, $I=384/625$) that discrete derivatives $\partial_T f$ satisfy exact $L_2$ equality:
     $$\mathcal{I}_T^{\mathrm{analytic}}[f] = \|\partial_T f\|_2^2 = \frac{1}{(p(1-p))^{|T|}} \sum_{S \supseteq T} \widehat{f}(S)^2.$$
2. **Low-Degree Markov Tail & Global Hypercontractivity Clean-Up (`Eq. eq:remove_high_eg`, `Claim claim:g_h_close`):**
   - Verified $W^{>d}[f] \le \frac{I[f;\mu_p]}{2d}$ on all benchmarks and verified exact exponent balance for $\eta = 2^{-20d}$: $5^d \eta^{1/4} = (5/32)^d$, ensuring $\frac{1}{2} d (5/32)^d \le 5/64 < 1$ across $d \ge 1$.
3. **Exact Fourier-to-AND Pseudo-Character & Variance Cancellation (`Eq. eq:pseudo_character_to_and`, `Claim claim:hy_close`):**
   - Proved $\mathbb{E}_{y\sim \mu_p^S}[\chi_{S,y}(x)] = \chi_S^p(x)$ and bias-independent second moment $\mathbb{E}_{x,y}[\chi_{S,y}(x)^2] = 2^{|S|}$ (via $\Pr[x_i \ne y_i] = 2p(1-p)$ cancelling $p(1-p)$ in the denominator!), bounding AND-basis sampling variance by $\frac{2^d - 1}{m} < \varepsilon$ at $m = 2^d / \varepsilon$.
   - **Minor LaTeX note:** Eq. (380) in `Claim claim:hy_close` carries a stray closing parenthesis `(x))` inside the expectation brackets; mathematics is unaffected.

## 2. Verification Artifacts
- [verify_friedgut_dnf_decision_list.py](verify_friedgut_dnf_decision_list.py): pure-stdlib zero-float rational verifier (`OVERALL: ALL PASS`, `CERT_SHA256 = 99e1d03aa2c363f57b84caea265df179ccec47fa3ae723c164c3f387edffc6f4`).
- [FriedgutDnfDecisionList.lean](FriedgutDnfDecisionList.lean): 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
- [cert_friedgut_dnf_decision_list.json](cert_friedgut_dnf_decision_list.json): canonical JSON certificate.
