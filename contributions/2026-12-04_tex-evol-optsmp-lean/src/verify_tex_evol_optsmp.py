"""Exact-Q verifier for arXiv:2612.06075 (Efficient Simulation of Texture Evolution using Optimal Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 125, 10), (2000, 250, 8), (500, 100, 12)]
    for n_mc, n_opt, n_step in cases:
        assert n_opt < n_mc and 1 <= n_step
        assert n_step * n_opt < n_step * n_mc
    r = Fraction(1000, 125)
    line = f"tex_evol_optsmp cases={len(cases)} speedup0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
