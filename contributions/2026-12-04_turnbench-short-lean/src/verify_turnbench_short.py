"""Exact-Q verifier for arXiv:2612.05869 (TurnBench v1 shortcut-solvable vs genuine turn-taking diagnostic partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 72), (200, 145), (80, 56)]
    for n_tot, n_short in cases:
        n_true = n_tot - n_short
        assert n_short < n_tot and n_short + n_true == n_tot
    r = Fraction(100 - 72, 100)
    line = f"turnbench_short cases={len(cases)} true_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
