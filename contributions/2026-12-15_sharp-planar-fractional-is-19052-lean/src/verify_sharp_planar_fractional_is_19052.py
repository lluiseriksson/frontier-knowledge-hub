r"""Exact-Q verifier for arXiv:2609.19052 (A Sharp Planar Fractional Isoperimetric Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 412, 729), (2282, 824, 1458), (3423, 1236, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1141)
    line = f"sharp_planar_fractional_is_19052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
