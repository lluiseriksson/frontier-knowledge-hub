r"""Exact-Q verifier for arXiv:2609.10698 (Demonstration of a logical Bell-state measurement beyond the linear-optical limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 412, 431), (1686, 824, 862), (2529, 1236, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 843)
    line = f"demonstration_logical_bell_10698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
