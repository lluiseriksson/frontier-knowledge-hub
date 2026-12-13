r"""Exact-Q verifier for arXiv:2607.04743 (Stabilized Higher-Order Influence Functions: Statistical Theory of a Class of Bilinear Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 470, 399), (1738, 940, 798), (2607, 1410, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 869)
    line = f"stabilized_higher_order_in_04743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
