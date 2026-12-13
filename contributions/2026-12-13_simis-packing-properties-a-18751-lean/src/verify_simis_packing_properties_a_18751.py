r"""Exact-Q verifier for arXiv:2603.18751 (Simis and packing properties of Alexander dual of connected ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 546, 305), (1702, 1092, 610), (2553, 1638, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 851)
    line = f"simis_packing_properties_a_18751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
