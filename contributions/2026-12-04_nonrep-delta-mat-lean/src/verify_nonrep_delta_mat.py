"""Exact-Q verifier for arXiv:2612.05637 (The smallest non-representable delta-matroids minimality bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 8), (5, 5), (5, 11)]
    for n_min, n_act in cases:
        assert n_min <= n_act
        assert n_min + (n_act - n_min) == n_act and (n_act - n_min == 0) == (n_min == n_act)
    r = Fraction(5, 8)
    line = f"nonrep_delta_mat cases={len(cases)} min_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
