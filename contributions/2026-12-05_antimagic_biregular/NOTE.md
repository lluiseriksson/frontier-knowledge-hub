# Cycle #483: arXiv:2408.11931 — Antimagic Labellings of $(k,2)$-Bipartite Biregular Graphs

- **Paper:** *Antimagic labellings of $(k,2)$-bipartite biregular graphs* (Grégoire Beaudoire, Cédric Bentz, Christophe Picouleau; `arXiv:2408.11931`, `math.CO`).
- **Lean 4.36.0 (`AntimagicBiregular.lean`):** 20 constructive theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`) formalizing the `K_{k,2}` parity separation (`sigma(v_i) = 4i - 1 == 3 mod 4` vs `k^2 == 0,1 mod 4` vs `k(k+1)` even), degree-2 consecutive-pair spacing (`|\sigma(v_1)-\sigma(v_2)| >= 4`), Step-1 greedy alternating-sum bound `m_i + M_i - 1`, Section 3 root dominance `sigma(r) >= 3m - 9 > 2m - 1`, Section 6 even-`k` `Case 1`/`Case 2` cross-layer lower bounds `(k-1)t_i^k(k/2 - 2) + (k-1)(k-2)/2 + 2 > 0`, `k == 0 mod 4` component label-sum parity (`Theorem 4`), and the `k = 4a` & `k = 4a + 2` Eulerian subdivision separation (`Theorem 5`).
- **Exact Zero-Float Python Verifier (`verify_antimagic_biregular.py`):**
  - Implemented **all** constructive algorithms of the paper end-to-end over exact integers:
    1. `Lemma 1`: explicit `K_{k,2}` antimagic labelling for `k=3..20`.
    2. **Section 3 (`k >= 3` odd) layer-by-layer greedy `F_i` + sorted Step 2 + Step 3 algorithm:** verified bijective `[1..|E|]` edge labellings and pairwise distinct vertex-sums across 1-subdivisions of `K_4`, `K_{3,3}`, Petersen (`k=3`), `K_6` (`k=5`), and non-subdivision `(3,2)` & `(5,2)` bipartite graphs containing induced `C_4`'s (`|V| = 10..42`).
    3. **Section 6 (`k >= 4` even) all 3 branches (`|F_i| = 2 mod 4`, `0 mod 4` with `t_i^k = 0`, `0 mod 4` with `t_i^k > 0`) & Theorem `NonConnectedkEven` (`k = 0 mod 4`):** verified on multi-layer connected and disconnected `(4,2)` and `(6,2)` graphs (forcing multi-component `k=4` parity root separation).
    4. **Theorem `Subdivision` (Eulerian circuit orientation):** verified exact `k=4a` (`2f, 2f-1`) and `k=4a+2` (`f, f+(2a+1)n`) 1-subdivision antimagic labellings from base antimagic labellings of `K_5`, `K_{4,4}`, and `K_7`.
  - **Caught Typos in `main.tex`:**
    1. **Line 1060:** typo `"inverval"` (for `"interval"`).
    2. **Lines 436-454 (TikZ `K_{k,2}`):** internal TikZ node names `(r)` and `(u)` are swapped relative to their printed `$u$` and `$r$` labels (though the edge labels match the printed `$u$` and `$r$` formulas in line 458).
