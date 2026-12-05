# Scratchpad Complexity of Autoregressive Multiplication with Hard Attention (arXiv:2611.35367)

- **Paper:** *The Scratchpad Complexity of Autoregressive Multiplication with Hard Attention* (Kundan Baliga, Ryan Kim, UIUC)
- **Source inspected:** `main.tex` (`1-100`), `icml-front.tex` (`1-277`), `sec-cot.tex` (`1-78`), `app-cot.tex` (`1-100`)
- **Domain:** Transformer expressivity, circuit complexity ($\mathrm{AC}^0$), chain-of-thought lower bounds, Fourier analysis

## Core Mathematical & Algorithmic Takeaways

1. **Resolution of True-Prefix Parity Conjecture & Linear CoT Lower Bound (`Theorem thm:cot-avg`, `Corollary cor:icml-one-layer-linear`):**
   - Resolves Amiri Bavandpour et al.'s Conjecture C.5: for uniform $N$-bit operands $(X, Y)$, no fixed-depth causal top-$k$ hard-attention transformer with constant heads $H$ and $t \le c_0 N$ auxiliary tokens generates the $2N$-bit product with non-vanishing probability ($P \le e^{-c_1 N}$), even with unbounded/growing vocabulary.
   - Explicitly, for 1 layer, $h = Hk$, $N \ge 4096h$, and $s \le \lfloor N/(64h) \rfloor$ scratch tokens (`Corollary cor:icml-one-layer-linear`), exact generation fails except with probability $\le 2(s + 1)(2^{-N/(4096h)} + 2^{-N/8192})$. Allowing $\lfloor N/32768 \rfloor$ deletions yields $P \le 2^{-N/32768}$ (`Corollary cor:icml-generation-edits`).
   - Matching **upper bound**: a 1-layer, 1-head fixed-routing packed FFT achieves exact multiplication using $O(N)$ scratch tokens, $O(N)$ vocabulary, and $O(1)$ hidden dimension.
2. **Modular Interval Width Lemma & Top-$k$ State Fanout (`icml-front.tex`, `Lemma lem:nexttok`, `Lemma lem:joint`):**
   - **Interval Width Separation:** When $Y \ge 2^{N-2}$ (occurring on $3/4$ of $N$-bit operands), knowledge of the upper prefix $M_{<N}$ narrows $X \cdot Y$ to width $2^{N+1}$, hence $X$ lies in an interval of length $\lfloor 2^{N+1}/Y \rfloor \le 8$; supplying $X \bmod 8$ determines $X$ uniquely (`7/8` exact next-bit predictor vs $1/2 + o(1)$ for fixed-depth top-$k$ attention).
   - **Next-Token State Recurrence:** Over literal context length $n$, top-$k$ attention states grow by $V_{\ell+1} \le V_\ell^{1 + Hk}$, yielding $V_L \le (2n)^{(1 + Hk)^L}$ (`Lemma lem:nexttok`), while joint Taylor amplification of $b$ bits to degree $m$ uses $\binom{b+m}{b} \le 2^{b+m}$ terms (`Lemma lem:joint`).
3. **Worst-Case Variable-Length List Cover (`Theorem thm:cot-worst`, `Lemma lem:listcover`):**
   - Combines Sidon embeddings ($r = \Theta(\sqrt{N/\log N})$ free bits), random-order influence lower bounds ($\sum I(F_{j,\ell}) \ge cr/k$), and Boppana's theorem ($\le C_d (\log 2S)^{d-1}$) to prove $s + 1 = \Omega_{L,H}((\sqrt{N/\log N}/(\log N)^{2L+2})^{1/(2L+3)})$ in the worst case without Conjecture C.5.
4. **Routing Relevance (`pc-main`, `msi`):**
   - Exact zero-float proofs of the width-8 modular disambiguation (`Y >= 2^{N-2} => 2^{N+1} <= 8*Y`), explicit CoT exponent thresholds (`N >= 4096*h`, `s <= N/(64*h)`), top-$k$ branching recurrence exponents `(1 + H*k)^L`, and binomial amplification bound $\binom{b+m}{b} \le 2^{b+m}$.
