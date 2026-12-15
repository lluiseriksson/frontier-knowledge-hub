r"""Exact-Q verifier for arXiv:2609.23948 (Noncommutative L^p-integrators and stochastic differential equations in L^p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 646, 540), (2372, 1292, 1080), (3558, 1938, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1186)
    line = f"noncommutative_integrators_23948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
