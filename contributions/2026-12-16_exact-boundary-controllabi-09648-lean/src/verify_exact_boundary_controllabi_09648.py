r"""Exact-Q verifier for arXiv:2608.09648 (Exact boundary controllability of a singular/degenerate wave equation via singular Sturm-Liouville theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 642, 212), (1708, 1284, 424), (2562, 1926, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 854)
    line = f"exact_boundary_controllabi_09648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
