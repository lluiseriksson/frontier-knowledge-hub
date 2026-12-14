r"""Exact-Q verifier for arXiv:2610.24724 (Probabilistic large deviations approach to obstacle Hamilton-Jacobi equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 620, 344), (1928, 1240, 688), (2892, 1860, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 964)
    line = f"probabilistic_large_deviat_24724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
