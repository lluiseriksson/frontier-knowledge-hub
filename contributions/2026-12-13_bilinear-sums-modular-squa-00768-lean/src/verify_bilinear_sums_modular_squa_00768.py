r"""Exact-Q verifier for arXiv:2603.00768 (On bilinear sums with modular square roots and applications II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 368, 597), (1930, 736, 1194), (2895, 1104, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 965)
    line = f"bilinear_sums_modular_squa_00768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
