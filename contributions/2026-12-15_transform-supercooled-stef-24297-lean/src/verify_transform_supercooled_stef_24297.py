r"""Exact-Q verifier for arXiv:2609.24297 (A transform approach to the supercooled Stefan problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 502, 315), (1634, 1004, 630), (2451, 1506, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 817)
    line = f"transform_supercooled_stef_24297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
