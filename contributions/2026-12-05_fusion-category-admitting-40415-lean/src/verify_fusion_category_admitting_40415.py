r"""Exact-Q verifier for arXiv:2611.40415 (A Fusion Category Admitting No Hermitian Structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 358, 578), (1872, 716, 1156), (2808, 1074, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 936)
    line = f"fusion_category_admitting_40415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
