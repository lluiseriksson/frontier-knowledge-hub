# Frontier Radar Sweep #2 — Late-November 2026 arXiv & GitHub Lean 4 Releases (2026-11-29)

Multi-platform sweep covering late-November 2026 arXiv preprints (`cs.CC`, `math.CO`, `quant-ph`) and newly published Lean 4 frontier research repositories (Nov 24–29, 2026), cross-linked to `lluiseriksson` repositories and routed without overlap to `PC-man`, `MSI`, and `lenovo-ym`.

> **arXiv Terms & Licensing Notice:** Retrieved arXiv metadata/references follow arXiv's Terms of Use (https://info.arxiv.org/help/api/index.html). Always verify the individual license of each arXiv preprint before reuse.

---

## 1. Top GitHub Lean 4 Frontier Releases (Nov 24–29, 2026)

### A. `0thernes/catalytic-register-frontiers` (A. S. Donahue, `v1.1.0`, 2026-11-27)
- **URL:** https://github.com/0thernes/catalytic-register-frontiers | Zenodo DOI: `10.5281/zenodo.24517198` | Extends Vinciguerra (`arXiv:2609.18692`)
- **What it proves:** Zero-Mathlib Lean 4.35.0 formalization (8,930 lines, 5 kernels) characterizing 2-register passive catalytic programs over $\mathbb{F}_p$ via base-$p$ digit sums and improving the 4-register powering exponent from $\log_5 4 \approx 0.8614$ to $\log_{13} 8 \approx 0.8107$.
- **DIRECT CONTRIBUTION ALREADY BUILT:** We refuted Donahue's claimed $\Theta(m^4)$ matrix-powering Pareto optimality of `prog5_x7` (`cor:matpow`) by constructing **strictly quadratic-shear ($d=2$)** programs `quad_prog6_x9`, `quad_prog7_x11`, and the **Thue–Morse $\pm 1$ program `quad_prog8_x13`**, achieving the full world-record $O(N^{\log_{13} 8})$ matrix-powering exponent at $\Theta(m^4)$ scalar registers instead of $\Theta(m^{12})$ (**$\Theta(m^8)$ asymptotic reduction**; 12.3M× smaller at $m=16$!). See [`contributions/2026-11-29_catalytic-quadratic-shear/`](../contributions/2026-11-29_catalytic-quadratic-shear/).
- **Open Frontier Problem:** Can **two-way** 3-register passive programs (allowing both $v \leftarrow v + Q(u)$ and $u \leftarrow u + R(v)$, plus $v \leftarrow v + \beta x$) break the $D \le 2t - 3$ degree ceiling and beat $\log_{13} 8 = 0.810714$? Or is $D \le 2t - 3$ a provable barrier for all 1-way `Pass3Instr` programs?

### B. `nathanael-fijalkow/ParityGamesInPtime` (N. Fijalkow, 2026-11-25)
- **URL:** https://github.com/nathanael-fijalkow/ParityGamesInPtime
- **What it proves:** Full Lean 4 Turing-machine polynomial-time theorem `parityGames_in_P` (`Turing.TM2ComputableInPolyTime`) in 2,150 lines by building on OpenAI's Nov 24 *Strongly polynomial linear programming* (`PriceGame.extremalSignRecovery`), bypassing Theorem 11 via a shorter direct route.
- **Bridge to `lluiseriksson`:** Direct bridge to [`lluiseriksson/strongly-poly-lp-certificates`](https://github.com/lluiseriksson/strongly-poly-lp-certificates) (strongly polynomial LP, convex QP, and mean-payoff games!).
- **Opportunity:** Extract exact-$\mathbb{Q}$ witness certification for parity-to-mean-payoff reduction and extremal sign recovery barriers without needing OpenAI's full 28 GB Lean library.

### C. `samueleverett01/bss-permanent-separations` (S. Everett, 2026-11-26)
- **URL:** https://github.com/samueleverett01/bss-permanent-separations
- **What it proves:** Lean 4 formalization of BSS real-model separations $\mathrm{NP}_{\mathbb{R}} \neq \mathrm{PAR}_{\mathbb{R}}$, $\mathrm{coNP}_{\mathbb{R}} \neq \mathrm{PAR}_{\mathbb{R}}$, $\Sigma_2^{\mathbb{R}} \neq \mathrm{PAR}_{\mathbb{R}}$, $\mathrm{AM}_{\mathbb{R}} \neq \mathrm{PAR}_{\mathbb{R}}$, $\mathrm{BIP}_{\mathbb{R}} \neq \mathrm{PAR}_{\mathbb{R}}$ via the real permanent, conditional on `VP ≠ VNP` (OpenAI Nov 23, 2026).
- **Bridge to `lluiseriksson`:** Direct bridge to [`lluiseriksson/permanent-hamiltonian-certificates`](https://github.com/lluiseriksson/permanent-hamiltonian-certificates) (Valiant coupling gadgets, char-2 permanent/Hamiltonian dichotomies, Cayley-orthogonal Boson-Sampling).

---

## 2. High-Signal Late-November 2026 arXiv Preprints

| arXiv ID | Title & Authors | Core Contribution | Bridge to `lluiseriksson` Repos |
|---|---|---|---|
| [`arXiv:2611.23109`](https://arxiv.org/abs/2611.23109) | *Derandomized Sunflowers and Radical Lower Bounds* (Cavalar, Fabris, Mukhopadhyay, Srinivasan, Yehudayoff) | Derandomized sunflower lemmas via method of moments + algebraic/monotone circuit lower bounds | Direct bridge to [`sunflower-base-certificates`](https://github.com/lluiseriksson/sunflower-base-certificates) & OpenAI's Nov 24 *An exponential bound for sunflowers* |
| [`arXiv:2611.05250`](https://arxiv.org/abs/2611.05250) | *The sum-of-squares complexity of linear-algebraic principles* (D. Kunisky, X. Yu) | SoS lower bounds for polynomial systems encoding **matrix rigidity**, sign rank, tensor CP rank, and ABPs | Direct bridge to `ObuchiYuki/fourier-bounded-depth`, our simultaneous rigidity theorem, and [`paper151-sharp-low-degree-spectral-tests`](https://github.com/lluiseriksson/paper151-sharp-low-degree-spectral-tests) |
| [`arXiv:2611.14140`](https://arxiv.org/abs/2611.14140) | *Davenport Constants of High-Dimensional Integer Sets* (S. Kuhlmann, T. Oertel, N. Wengiel) | High-dimensional integer zero-sum sequences & Davenport constant bounds | Direct bridge to [`heisenberg-large-davenport`](https://github.com/lluiseriksson/heisenberg-large-davenport) |
| [`arXiv:2611.12795`](https://arxiv.org/abs/2611.12795) | *A short proof of the Aaronson–Ambainis Conjecture via the completion framework* | Resolves Aaronson–Ambainis Conjecture (quantum query complexity vs. classical block sensitivity/influence) | Bridges to [`paper151-sharp-low-degree-spectral-tests`](https://github.com/lluiseriksson/paper151-sharp-low-degree-spectral-tests), [`graph-slepian-area-laws`](https://github.com/lluiseriksson/graph-slepian-area-laws), and quantum query separations (`openai/math` Oct 5 nearly quartic separation) |
| [`arXiv:2611.21723`](https://arxiv.org/abs/2611.21723) | *Black holes as black boxes: a query lower bound on python's lunch decoding* | Strict $\Omega(2^{m/2})$ quantum query lower bound for holographic bulk-reconstruction decoding | Bridges to quantum circuit/entanglement repos ([`quantum-entropic-metric-geometry`](https://github.com/lluiseriksson/quantum-entropic-metric-geometry), [`paper149-quantum-rugosity-barriers`](https://github.com/lluiseriksson/paper149-quantum-rugosity-barriers)) |

*Note on `lenovo-ym` (Yang–Mills):* No new Nov 2026 arXiv preprint surfaced that alters `THE-ERIKSSON-PROGRAMME`'s `hRpoly` / continuum 4D lattice Yang–Mills pathway; `lenovo-ym` remains 100% uninterrupted.
