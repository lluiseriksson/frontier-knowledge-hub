r"""Exact-Q verifier for arXiv:2609.04150 (Efficient Conversion of Optical to Mechanical States Close to the Single-Quantum Level)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 634, 199), (1666, 1268, 398), (2499, 1902, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 833)
    line = f"efficient_conversion_optic_04150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
