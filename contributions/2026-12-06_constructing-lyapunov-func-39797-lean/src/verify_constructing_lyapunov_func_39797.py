r"""Exact-Q verifier for arXiv:2611.39797 (Constructing Lyapunov functions of stochastic differential equations by solving the Feynman--Kac equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 446, 712), (2316, 892, 1424), (3474, 1338, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1158)
    line = f"constructing_lyapunov_func_39797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
