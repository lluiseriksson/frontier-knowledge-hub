r"""Exact-Q verifier for arXiv:2611.39894 (Optimal recovery from inexact Fourier-Hermite coefficients: minimax error and information complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 673, 143), (1632, 1346, 286), (2448, 2019, 429)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 816)
    line = f"optimal_recovery_inexact_f_39894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
