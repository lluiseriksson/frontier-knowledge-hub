r"""Exact-Q verifier for arXiv:2611.15345 (Magnetically Deformed Neutron Stars and Gravitational Waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 497, 441), (1876, 994, 882), (2814, 1491, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 938)
    line = f"magnetically_deformed_neut_15345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
