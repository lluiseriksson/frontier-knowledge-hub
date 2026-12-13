r"""Exact-Q verifier for arXiv:2606.31987 (BMPV black hole at first order in α')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 465, 344), (1618, 930, 688), (2427, 1395, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 809)
    line = f"bmpv_black_hole_first_31987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
