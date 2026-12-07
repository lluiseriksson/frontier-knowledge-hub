# Cycle #1376 — An EPTAS for Makespan Minimization on Uniform Machines

- **Source:** [arXiv:2612.07761](https://arxiv.org/abs/2612.07761) (`cs.DS`)
- **Author:** Klaus Jansen
- **Scope:** Exact `fractions.Fraction` verification of Lemma `lem:prune` (`s_max / s_min <= n / delta`, $\mathrm{OPT} \le \mathrm{OPT}_{\mathrm{ret}} \le (1+\delta)\mathrm{OPT}$) on exact backtracking uniform-machine schedules, Lemma `lem:grid` (`eq:round`, parity-midpoint doubling $g_{\ell,r} + g_{\ell,r'} = g_{\ell+1,(r+r')/2}$), and Lemma `lem:density` prefix weight caps ($\le 8qz$), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_uniform_machines_makespan_eptas.py`](verify_uniform_machines_makespan_eptas.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`UniformMachinesMakespanEptas.lean`](lean/UniformMachinesMakespanEptas.lean)
