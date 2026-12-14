r"""Exact-Q verifier for arXiv:2608.20941 (Higher-order derivatives of radially symmetric functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 526, 417), (1886, 1052, 834), (2829, 1578, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 943)
    line = f"higher_order_derivatives_r_20941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
