# Cycle #468 — arXiv:1701.03768 (`Complexity of regular bifix-free languages`)

**Authors:** Robert Ferens, Marek Szykuła (University of Wrocław)
**Source:** [arXiv:1701.03768](https://arxiv.org/abs/1701.03768) (`main.tex`)

## Key Findings & Independent Verification

1. **Exhaustive Audit of Maximal Bifix-Free Semigroup $\mathbf{W}_{\mathrm{bf}}^{\ge 6}(n)$ (`def:Wbf`):**
   - Enumerated all `213` transformations ($5^3 + 4^3 + 3\cdot 2^3$) at $n = 6$: checked exact semigroup closure over all `45,369` compositions, zero colliding pairs $\{p,q\}\subseteq Q_M$, and full focusing across every pair in $Q_M$.
2. **Ternary Universal Witness $\mathcal{D}_n$ Verified by Full DFA Determinization & Minimization (`def:most_complex_operations`, `thm:most_complex_operations`):**
   - Explicitly constructed $\mathcal{D}_n(a,b,c)$ ($n\in\{7,8,9\}$) and dialect $\mathcal{D}_n(a,c,b)$, verifying minimality and exact tight bounds via Moore state minimization:
     - **Star:** `n-1` (`6, 7, 8`); **Reversal:** $2^{n-3}+2$ (`18, 34, 66`);
     - **Paired $(m=7, n=8)$:** Union `41` (`mn-(m+n)`), SymDiff `41`, Intersection `23` (`mn-3(m+n-4)`), Difference `27` (`mn-(2m+3n-9)`), and Product `13` (`m+n-2`).
3. **Reversal Magic-Number Freedom & Atom Complexity Bounds (`thm:reversal_magic`, `thm:atoms_upper_bound`):**
   - Constructed minimal reversal DFAs for $n=6$ reaching every integer state count $\alpha \in [6, 10]$ with zero gaps, and verified closed-form atom upper bounds for all middle subsets $\emptyset \ne S \subseteq \{1,2,3\}$.
