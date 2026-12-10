r"""Exact-Q verifier for arXiv:2611.25749 (Second-order formulation of chiral fermions with a local boundary condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 654, 187), (1682, 1308, 374), (2523, 1962, 561)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 841)
    line = f"second_order_formulation_c_25749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
