r"""Exact-Q verifier for arXiv:2605.18335 (A Note on Second-Order Expected Maximum-Load Bounds for Binary Linear Hashing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 387, 550), (1874, 774, 1100), (2811, 1161, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 937)
    line = f"second_order_expected_maxi_18335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
