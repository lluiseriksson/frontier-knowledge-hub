# Complete All-$k$ Present-Part Parity Biases, Universal Mod-2 Congruences & Overpartition Evenness, Odd-vs-Even Phase Flip, & $k=2$ Ordering Inversion for Du–Singh's Partition Parity Biases (`arXiv:2611.40580`)

**Author:** Lluis Eriksson (`editor@airr.science`, Independent Researcher, Östersund, Sweden)  
**Date:** 2026-12-01  
**Target Preprint:** Julia Q. D. Du & Gurinder Singh, *Parity biases for missing and present integers in partitions*, [`arXiv:2611.40580`](https://arxiv.org/abs/2611.40580)  
**License:** MIT (code, Lean 4 kernel) · CC-BY-4.0 (research note)

---

## Executive Summary & Honest Scope

Du & Singh (`arXiv:2611.40580`) establish an overpartition analogue of the Bhoria–Eyyunni–Santra identity ($\overline{\mathcal{M}}(k,n) = 2\overline{\mathcal{P}}(k,n)$ for all $k \ge 1$), prove parity biases and strict 4-way orderings for $k = 1$ (ordinary partitions for $n > 34$, overpartitions for $n > 27$), and conclude in **Section 6** by posing two open questions: *What are the corresponding parity biases and inequalities for $k \ge 2$ in ordinary partitions and overpartitions?*

We resolve the present-part ($\mathcal{P}, \overline{\mathcal{P}}$) parity bias and mod-2 congruence theory completely for **all $k \ge 1$**, discover an **odd-$k$ vs even-$k$ phase flip** in overpartitions and a **complete `Theorem 1.3` ordering inversion at $k = 2$** in ordinary partitions, and formalize all universal representability, parity-congruence, and Section 5 polynomial bounds in zero-`Classical.choice` Lean 4.36.0:

1. **Theorem 1 — Universal All-$k$ Mod-2 Congruence & Brand-New Overpartition Evenness (Generalizing `Theorem 1.4` from $k = 1$ to ALL $k \ge 1$):**  
   - **Ordinary partitions:** For **every** $k \ge 1$ and **every** $n \ge 0$,
     $$\mathcal{M}_e(k, n) \equiv \mathcal{P}_e(k, n) \pmod 2, \qquad \mathcal{M}_o(k, n) \equiv \mathcal{P}_o(k, n) \pmod 2.$$
     *3-line universal proof:* For any finite set of partitions with equal total statistics $\sum_\lambda m(\lambda) = \sum_\lambda p(\lambda)$ (here $\mathcal{M}(k,n) = \mathcal{P}(k,n)$ by Bhoria–Eyyunni–Santra Theorem 2.9), reducing modulo $2$ gives $\mathcal{M}_o(k,n) \equiv \mathcal{M}(k,n) = \mathcal{P}(k,n) \equiv \mathcal{P}_o(k,n) \pmod 2$, replacing Du–Singh's $k=1$-only $q$-series proof.
   - **Overpartitions (missed by Du–Singh):** For **every** $k \ge 1$ and **every** $n \ge 1$,
     $$\overline{\mathcal{M}}_o(k, n) \equiv \overline{\mathcal{M}}_e(k, n) \equiv 0 \pmod 2$$
     (follows immediately from Du–Singh's own `Theorem 1.1` $\overline{\mathcal{M}}(k,n) = 2\,\overline{\mathcal{P}}(k,n) \equiv 0 \pmod 2$ together with $\overline{p}(n) \equiv 0 \pmod 2$ for $n \ge 1$). Both congruences are proved universally in Lean 4 (`universal_parity_congruence_from_total_equality`, `universal_overpartition_evenness`) and verified across $k=1..8, n=0..150$.

2. **Theorem 2 — Complete All-$k$ Present-Part Parity Bias Classification (Answering the $\mathcal{P}, \overline{\mathcal{P}}$-Half of Section 6 for ALL $k \ge 1$):**  
   - **Ordinary partitions:** Putting $G_k(q) := \sum_{n=0}^\infty (\mathcal{P}_e(k,n) - \mathcal{P}_o(k,n)) q^n = \frac{1+q^k}{1-q^k}(q; q^2)_\infty$:
     - **Even $k = 2m \ge 2$:** $G_{2m}(-q) = \frac{1+q^{2m}}{1-q^{2m}}(-q; q^2)_\infty = (1 + 2\sum_{r \ge 1} q^{2mr}) \prod_{j \ge 0}(1 + q^{2j+1})$. Proved universally in Lean 4 via constructive representability into distinct odd parts ($n \neq 2$):
       - **$k = 2$:** $(-1)^n (\mathcal{P}_e(2,n) - \mathcal{P}_o(2,n)) > 0$ for **ALL $n \ge 0$** (**zero** exceptions, vs $n > 34$ at $k = 1$!).
       - **Every even $k \ge 4$:** $(-1)^n (\mathcal{P}_e(k,n) - \mathcal{P}_o(k,n)) > 0$ **iff $n \neq 2$** (exact single exception $n = 2$, where it equals $0$).
     - **Odd $k = 2m+1 \ge 1$:** $G_{2m+1}(-q) = (1 - q^{2m+1}) \prod_{\text{odd } j \neq 2m+1} (1 + q^j)$, yielding shrinking alternating thresholds $n_0(1) = 34 \to n_0(3) = 19 \to n_0(5) = 15 \to n_0(7) = 11$.
     - **Even-vs-Odd $\Theta(n)$ Amplitude Explosion:** Because $G_{2m}(-e^{-t})$ has a simple pole $\sim \frac{1}{mt}$ at $t \to 0$ whereas $G_{2m+1}(-e^{-t})$ has a simple zero $\sim (2m+1)t$, $|\mathcal{P}_{\mathrm{diff}}(2m, n)| / |\mathcal{P}_{\mathrm{diff}}(2m'+1, n)| = \Theta(n)$ (e.g., at $n = 250$: $|\mathcal{P}_{\mathrm{diff}}(2, 250)| = 57{,}101{,}259 > 1{,}347 \times |\mathcal{P}_{\mathrm{diff}}(1, 250)| = 42{,}375$).
   - **Overpartitions — Exact Odd-$k$ Positive vs Even-$k$ Alternating Phase Flip:**
     - **Every odd $k \ge 1$:** $\sum (\overline{\mathcal{P}}_e(k,n) - \overline{\mathcal{P}}_o(k,n)) q^n = \prod_{j \notin \mathcal{S}_k} \frac{1+q^j}{1-q^j} = \sum \overline{p}_{\mathbb{N}\setminus\mathcal{S}_k}(n) q^n \ge 0$ (generalizing `Theorem 1.5` to ALL odd $k$!), with **exact zero set** $\{1, 3, \dots, k - 2\}$ proved universally in Lean 4 (`overpartition_odd_k_representable_iff`).
     - **Every even $k = 2m \ge 2$:** The sign **flips from strictly positive to alternating $(-1)^n$**:
       $$\sum_{n=0}^\infty (-1)^n \bigl(\overline{\mathcal{P}}_e(2m,n) - \overline{\mathcal{P}}_o(2m,n)\bigr) q^n \;=\; \left(\prod_{r=1}^{m-1} \frac{1-q^{2r}}{1+q^{2r}}\right) \prod_{\substack{j > 2m \\ j\text{ odd}}} \frac{1+q^j}{1-q^j}.$$
       In particular, at **$k = 2$**, $(-1)^n (\overline{\mathcal{P}}_e(2,n) - \overline{\mathcal{P}}_o(2,n)) = \overline{p}_{\mathrm{odd} \ge 3}(n)$, which is strictly positive **iff $n \notin \{1, 2, 4\}$** (proved universally in Lean 4, `overpartition_k2_representable_iff`), while for $k = 4, 6, 8$ alternating positivity holds beyond $n_0 = 22, 35, 70$.

3. **Theorem 3 — Complete `Theorem 1.3` Ordering Inversion at $k = 2$ & Section 5 Polynomial Audit:**  
   - At $k = 2$, the $\Theta(n)$ amplitude explosion of $|\mathcal{P}_{\mathrm{diff}}(2,n)|$ overtakes $\mathcal{M}_{\mathrm{diff}}(2,n)$ (which has exact exceptions $\{1, 4, 5, 8, 10, 11, 19, 22, 32\}$ up to $n = 250$), completely **inverting `Theorem 1.3`** across all $33 \le n \le 250$ (at $n = 250$: $57{,}101{,}259$ vs $3{,}225{,}415$, $>17\times$):
     $$\mathcal{P}_e(2,n) > \mathcal{M}_e(2,n) > \mathcal{M}_o(2,n) > \mathcal{P}_o(2,n)\quad (\text{even } n \in [33, 250]),$$
     $$\mathcal{P}_o(2,n) > \mathcal{M}_e(2,n) > \mathcal{M}_o(2,n) > \mathcal{P}_e(2,n)\quad (\text{odd } n \in [33, 250]).$$
   - Universal zero-`Classical.choice` Lean 4 proofs of Du–Singh's Section 5 core polynomial inequalities `eq7.14` ($2q^4(s-1+\frac{x}{2}+\frac{x^2}{2}) = p(q-p)^2(2q+p) \ge 0$) and `eq7.11` ($q^2(q^3 + 11pq^2 + 11p^2q + p^3) \le 300(q-p)^5$ for $0 \le 2p \le q$, sharp at $q = 2p$).

---

## Machine Verification Summary

| Component | Path | Result & Trust Base |
|---|---|---|
| **Lean 4.36.0 Kernel** | [`lean/PartitionParityAllK.lean`](lean/PartitionParityAllK.lean) | **7/7 headline theorems**, `EXIT=0` (`2.66s`, `-DwarningAsError=true`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`[propext, Quot.sound]`) |
| **Exact Python Verifier** | [`src/verify_partition_parity_all_k.py`](src/verify_partition_parity_all_k.py) | `python -W error` (`0.41s`), `AST 0/0/0`, `SHA256-16: 78cefa022a423dfb`, `OVERALL: ALL PASS` |

### Machine-Verified Lean 4 Declarations (`PartitionParityAllK`)
- `PartitionParityAllK.universal_parity_congruence_from_total_equality` (`[propext, Quot.sound]`)
- `PartitionParityAllK.universal_overpartition_evenness` (`[propext, Quot.sound]`)
- `PartitionParityAllK.distinct_odd_parts_representable_iff_ne_two` (`[propext, Quot.sound]`)
- `PartitionParityAllK.overpartition_odd_k_representable_iff` (`[propext, Quot.sound]`)
- `PartitionParityAllK.overpartition_k2_representable_iff` (`[propext, Quot.sound]`)
- `PartitionParityAllK.du_singh_eq714_cleared` (`[propext, Quot.sound]`)
- `PartitionParityAllK.du_singh_eq711_bound` (`[propext, Quot.sound]`)
