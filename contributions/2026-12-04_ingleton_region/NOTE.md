# Exact Verification of the Structure and Geometry of the Ingleton Region (arXiv:2612.04559)

**Paper:** *On the Structure and Geometry of the Ingleton Region for Pairs of Random Variables* (László Csirmaz & Előd P. Csirmaz, 2026).  
**Primary Breakthrough:** Defines the pair Ingleton region $\mathcal{W}(a,b) = \{\langle \mathbf{I}(a,b|c), \mathbf{I}(a,b|d), \mathbf{I}(c,d)\rangle\}$ and its stabilized limit $\mathcal{W}^*(a,b)$, proving convexity of $z^*(x,y)$ while demonstrating non-convexity, creases, and unbounded auxiliary alphabets for $\mathcal{W}(a,b)$; characterizes symmetric binary erasure regions (collapsing for $p \le 1/4$, closed-form corner $z_p(0,0) = \log 2 - h(2p)$ for $1/4 \le p \le 1/2$, four-atom surface bounded by $\alpha\beta \le 1/2$ at $p=1/2$), and proves that the minimal generalized Lagrange stationary distribution on the $n=4$ ($8$-bead) necklace attains exact Ingleton score $\log(4/5)$.

## Key Verified Claims & Exact Symbolic Entropic Proofs
1. **Ringing-Bells Prototype (`eq:ing`, lines 233–244):**  
   On independent unbiased bits $(c, d)$ with $a = \min(c,d), b = \max(c,d)$, exact symbolic prime-logarithm evaluation confirms $\mathbf{I}(a,b|c) = \mathbf{I}(a,b|d) = \mathbf{I}(c,d) = 0$ and $\square(abcd) = -\mathbf{I}(a,b) = 2\log 3 - \frac{7}{2}\log 2 < 0$.
2. **$n=4$ Necklace Optimal Distribution & Exact Score $\log(4/5)$ (`sec:ing-necklace`, `eq:6`, `eq:8`, `conj:n4`):**  
   Constructed the full explicit $4$-variable joint distribution over $\{0,\dots,n-1\}^4$ ($n=4, 6$), verified every single marginal entropy formula (`eq:1`–`eq:6`) identically, solved the Lagrange stationarity system $\frac{(x_{i-1}+x_i)^2(x_i+x_{i+1})^2}{x_i^3} = \text{const}$ for $k=2$ giving unique $x_0 = 4/5, x_1 = 1/5$, and reduced `eq:6` symbol-for-symbol via exact prime-log arithmetic to $1\cdot\log 4 - 1\cdot\log 5 = \log(4/5)$.
3. **Symmetric Binary Erasure Channels Across All Regimes (`sec:examples`, `claim:smallp`, `conj:half`):**  
   Verified exact independence $\mathbf{I}(c,d) = 0$ and $\mathbf{I}(a,b|c)=\mathbf{I}(a,b|d)=0$ for $p \le 1/4$ ($6$-atom table); verified $z_p(0,0) = \log 2 - h(2p)$ for $p \in [1/4, 1/2]$; and verified the $4$-atom parameterization at $p = 1/2$ showing $\mathbf{I}(c,d) = h(\alpha) + h(\beta) - \mathbf{H}(c,d) = 0 \iff \alpha\beta = 1/2$ and $\alpha\beta \le 1/2 \implies \alpha + \beta \le 3/2$.
4. **Envelope Structure, Fekete Stabilization & MMRV Uncertainty (`Claim w1`–`w2`, `Theorem wstar-convex`, `eq:en-in`):**  
   Formalized the lower-envelope slope bounds, $\phi_{2n} \le \phi_n$ Fekete subadditivity, rational Lagrange equilibrium $x_0=4/5, x_1=1/5$, and $\mathrm{Et}(a,b) + \mathrm{It}(a,b) \ge \mathbf{I}(a,b)$ in Lean 4.36.0 (`T1`–`T20`).

## Verification Files
- [verify_ingleton_region.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_ingleton_region/verify_ingleton_region.py): Zero-float symbolic prime-log entropy & joint-table verifier (`OVERALL: ALL PASS`) producing [cert_ingleton_region.json](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_ingleton_region/cert_ingleton_region.json).
- [IngletonRegion.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_ingleton_region/IngletonRegion.lean): 20 zero-dependency, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true` Lean 4.36.0 theorems.
