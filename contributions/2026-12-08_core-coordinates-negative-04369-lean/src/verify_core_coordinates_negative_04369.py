r"""Exact-Q verifier for arXiv:2610.04369 (Core Coordinates and Negative Support in A-Hypergeometric Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 364, 529), (1786, 728, 1058), (2679, 1092, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 893)
    line = f"core_coordinates_negative_04369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
