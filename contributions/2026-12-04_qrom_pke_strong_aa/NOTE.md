# Cycle #365: The Strong Aaronson–Ambainis Conjecture & Impossibility of PKE in the QROM (`arXiv:2612.06198`)

- **arXiv ID:** `2612.06198` (`quant-ph`, `cs.CC`, `cs.CR`)
- **Contribution ID:** `contributions/2026-12-04_qrom_pke_strong_aa`
- **Target Theorem Milestone:** `6,260 / 6,260` cumulative machine-checked Lean 4.36.0 theorems

## Summary of Audited Claims & Exact Verifications

1. **Exact $\mathbb{Q}(\sqrt{2})$ 2-Query Quantum Circuit & Hybrid / `Sim` Potential Identity:**
   - Implemented an exact pure-stdlib field $\mathbb{Q}(\sqrt{2})$ quantum query simulator on $N = 4$-bit Boolean oracles (`16` truth-table inputs, $q = 2$ phase queries) for both an all-query Hadamard circuit ($\sum_i \mathrm{QW}_{A,i}(x) = q = 2$) and a mixed $\mathbb{Q}(\sqrt{2})$ circuit with a non-query register ($\sum_i \mathrm{QW}_{A,i}(x) \le q = 2$).
   - Verified pointwise and expectation-level hybrid influence bounds $|p_A(x) - p_A(x^{(i)})|^2 \le 4 q\,\mathrm{QW}_{A,i}(x)$ and state-difference norm bounds across all $16 \times 4 = 64$ pairs per circuit.
   - Verified the `Sim` variance-potential drop identity
     $$\mathbb{E}_{b \in \{0,1\}}[\Phi_A(D \cup \{(i,b)\})] = \Phi_A(D) - a_{A,i}(D), \qquad a_{A,i}(D) = \left(\frac{\mu_A(D_0)-\mu_A(D_1)}{2}\right)^2$$
     exact to the last rational bit across all `65` non-leaf partial assignments $D \in \{0,1,*\}^4$ (`108` coordinate transitions per circuit).

2. **`AND_d` Influence Failure & Turturean Query-Pattern Algebra (`lem:pattern`, `lem:heavy`, `thm:main`):**
   - Verified $\mathrm{Inf}_i(\mathrm{AND}_d) = 2^{1-d}$ across $d = 1 \dots 12$.
   - Verified exact rational exponent propagation in `lem:pattern` ($2 + \tfrac{14}{5} = \tfrac{24}{5} = 12 \cdot \tfrac{2}{5}$) and `lem:heavy` ($q^{-2}, \varepsilon^4, L^{-1}$ cancellation with $\kappa_0^{2/5} = \frac{1}{64(C_1+1)}$ forcing $C_1 \kappa_0^{2/5} < \frac{1}{64}$).
   - Verified `clm:block` ($\frac{q}{h\ell} \le \frac{1}{8}$), `clm:query-count` ($8^{-c} \le \delta/4$), and ceiling factor $\ell \le \frac{9q}{h}$ across `24` concrete parameter tuples.

3. **QROM PKE Impossibility Attack Parameters (`thm:pke`, `clm:small`, `clm:challenge`):**
   - Verified across `18` parameter tuples $(q, \ell, \varepsilon)$:
     - `clm:all-rounds`: $3 t R 2^{2\ell} = \frac{3}{100}\varepsilon \le \frac{\varepsilon}{4}$,
     - `clm:small`: $\eta + \frac{\eta}{t} = t^2 + t \le 2t$,
     - `clm:challenge`: squared Cauchy–Schwarz challenge bound $\frac{4q^2}{R} \le \frac{\varepsilon^2}{16}$,
     - Query complexity exponent scaling $R \cdot W \sim q^{20}\varepsilon^{-12}(\ell + \log(q/\varepsilon))^{7/2}$.

## Artifacts & Checks
- Python verifier: [verify_qrom_pke_strong_aa.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_qrom_pke_strong_aa/verify_qrom_pke_strong_aa.py) (`python -W error`, pure stdlib, zero floats)
- JSON certificate: [cert_qrom_pke_strong_aa.json](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_qrom_pke_strong_aa/cert_qrom_pke_strong_aa.json)
- Lean 4.36.0 proof: [QromPkeStrongAa.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_qrom_pke_strong_aa/QromPkeStrongAa.lean) (`20` theorems, `lean -DwarningAsError=true`, zero `sorry`, zero warnings, zero `Classical.choice`)
