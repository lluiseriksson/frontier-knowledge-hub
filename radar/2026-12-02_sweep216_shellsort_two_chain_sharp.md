# Sweep #216: Sharp Lasota–Yorke Lower Bound and Exact Algebraic Markov Upper Bound for Two-Chain Shellsort (`arXiv:2611.40195`)

- **Date (UTC):** 2026-12-02
- **Target Paper:** Pang Wei, *"Shellsort on Random Interleavings of Sorted Chains: Optimal Divisibility Tables and Unrestricted Bounds"* (`arXiv:2611.40195`)
- **Contribution:** `#194` (`contributions/2026-12-02_shellsort_two_chain_sharp/NOTE.md`)
- **Opportunity ID:** `OPP-2026-12-02-240`
- **Key Breakthroughs:**
  1. Unconditionally collapses the main open interval for the two-chain Shellsort constant $\gamma$ (`thm:vr-two-variation`) by **`4.199×`** (closing **`76.18%`** of the gap), from $[1/(4\log\tau), 1094/(387\log 387)] \approx [0.410254, 0.474433]$ to $[\mathbf{0.458},\; \mathbf{0.4732841831}]$.
  2. Proves an exact discrete–continuous transfer-operator identity and an infinite $2\times 2$ algebraic Markov family $h_{k+2} = 7 h_{k+1} - 2 h_k$ (`1, 7, 47, 315, 2111, ...`), beating the paper's 3-step record at $p=4$ (`2111`) and converging to $\frac{13\sqrt{41}+9}{16\sqrt{41}\log((7+\sqrt{41})/2)} \approx 0.4732841831$.
  3. Proves $\gamma \ge 0.438$ via pure Lasota–Yorke peak-density bounding ($\Phi_0(V) = \log(1 + V/2)$) and $\gamma \ge 229/500 = 0.458$ via sawtooth integration-by-parts + $\Phi(V) = \frac{7}{5}\log(1 + \frac{3}{10}V) - \frac{V}{10V+3}$, certified unconditionally across all $(V, q) \in [0,\infty) \times (1,\infty)$ with exact zero-float rational interval arithmetic (`15,934` 2D + `71` 1D boxes + analytic tails).
  4. Certifies exact $\mathcal{Q}_a$ for all $a \in [2, 105]$ (`11` composite winners, all $q=4$, last $a=45$, exact rational switch at $a=45 \to 47$, last exception $a=97$).
- **Verification:** `verify_shellsort_two_chain_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `8c057778b4b70e6ab1f515181c8d522262868eb5a5e109744220a40228bdd42b`); `ShellsortTwoChainSharp.lean` (`14/14` theorems, `4/14` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3.74s`).
