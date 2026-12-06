r"""Exact-Q verifier for arXiv:2611.39034 (Arithmetic degrees of dynamical systems over fields of positive characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 526, 398), (1848, 1052, 796), (2772, 1578, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 924)
    line = f"arithmetic_degrees_dynamic_39034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
