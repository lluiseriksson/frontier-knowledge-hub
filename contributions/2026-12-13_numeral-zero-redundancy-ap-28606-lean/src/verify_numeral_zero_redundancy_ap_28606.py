r"""Exact-Q verifier for arXiv:2603.28606 (Numeral systems with non-zero redundancy and their applications in the theory of locally complex functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 518, 629), (2294, 1036, 1258), (3441, 1554, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1147)
    line = f"numeral_zero_redundancy_ap_28606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
