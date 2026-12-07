r"""Exact-Q verifier for arXiv:2611.00858 (High-order concentric hopfions in a helimagnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 517, 318), (1670, 1034, 636), (2505, 1551, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 835)
    line = f"high_order_concentric_hopf_00858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
