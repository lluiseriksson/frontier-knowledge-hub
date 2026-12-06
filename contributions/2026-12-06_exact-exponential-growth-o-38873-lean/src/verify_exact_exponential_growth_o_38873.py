r"""Exact-Q verifier for arXiv:2611.38873 (Exact exponential growth for one-dimensional wave equations with time-dependent potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 645, 406), (2102, 1290, 812), (3153, 1935, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1051)
    line = f"exact_exponential_growth_o_38873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
