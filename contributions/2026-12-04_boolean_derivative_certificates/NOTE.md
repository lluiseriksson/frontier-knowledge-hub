# Cycle #416: arXiv:2611.38941 — Boolean Derivative Certificates & Maximal ANF Terms

- **Paper:** *Boolean Derivative Certificates and Maximal ANF Terms* ([arXiv:2611.38941](https://arxiv.org/abs/2611.38941), Nicholas Smirnov)
- **Category:** `cs.CC`
- **Target Score:** `7,280 / 7,280` cumulative constructive Lean 4.36.0 theorems

## 1. Exact Mathematical Claims Audited & Verified
1. **Derivative–ANF Antichain Correspondence (`Prop. prop:deriv-formula` & `Thm. thm:correspondence`):**
   - Verified exhaustively across all $2^n$ assignments for 8 Boolean benchmarks (`const_0`, `const_1`, `linear_x0_xor_x2`, `and_3`, `maj_3`, `or_3`, `mixed_nonmax_x01_xor_x012`, `bent_4var_x0x1_xor_x2x3`) that $\mathbb{F}_2$ Möbius inversion $c_T = \bigoplus_{R \subseteq T} f(\mathbf{1}_R)$ reconstructs $f$ identically, subcube-parity derivatives $D_S f(b)$ match ANF projection $\bigoplus_{T \supseteq S} c_T \prod_{i \in T \setminus S} x_i$ pointwise, and $D_S f \equiv 1 \iff S$ is inclusion-maximal in $\operatorname{supp}(f)$.
2. **Nonconstancy Dichotomy & Section 5 Examples (`Prop. prop:finite`):**
   - Confirmed $\Delta_\partial(0) = \Delta_\partial(1) = \infty$ ($\operatorname{supp}(1) = \{\varnothing\}$ has no **nonempty** certificate), $\Delta_\partial(\mathrm{Linear}) = 1$, $\Delta_\partial(\mathrm{MAJ}_3) = 2$ ($c_{123} = 0$, maximal antichain $\{3, 5, 6\}$), and $\Delta_\partial(x_0 x_1 \oplus x_0 x_1 x_2) = 3$ (subsuming $\{0,1\}$ by $\{0,1,2\}$).
3. **Complexity Stratification of $\BCD$ (`Thm. thm:conp`, `Thm. thm:np`, `Prop. prop:sigma2`):**
   - Verified the fixed-$K$ $\mathsf{TAUT} \le_m^p \textsc{BCD}_K$ reduction gadget $f(x_1,\dots,x_K, y) = x_1 \cdots x_K \cdot \psi(y)$ at $K=2, m=2$: $\psi \equiv 1 \implies \Delta_\partial(f) = 2$ (unique certificate $X = \{0,1\}$), whereas $\psi = y_0 \lor y_1$ and $\psi = y_0 \oplus y_1$ force $\Delta_\partial(f) = 4 > 2$ and $\Delta_\partial(f) = 3 > 2$.
   - Verified the $k = n$ quantifier collapse ($2^{n-n} = 1$) and $\mathsf{SAT} \le_m^p \textsc{BCD}_n$ gadget $z \cdot \varphi(y)$.

## 2. Verification Artifacts
- [verify_boolean_derivative_certificates.py](verify_boolean_derivative_certificates.py): pure-stdlib zero-float exhaustive $\mathbb{F}_2$ verifier (`OVERALL: ALL PASS`, `CERT_SHA256 = 3d05bba36f1cf376567cbe33aa4fb9f5b75868d204ef5ca790978953e10ab5e1`).
- [BooleanDerivativeCertificates.lean](BooleanDerivativeCertificates.lean): 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
- [cert_boolean_derivative_certificates.json](cert_boolean_derivative_certificates.json): canonical JSON certificate.
