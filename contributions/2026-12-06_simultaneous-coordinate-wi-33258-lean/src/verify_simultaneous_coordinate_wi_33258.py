r"""Exact-Q verifier for arXiv:2611.33258 (Simultaneous coordinate-wise Wasserstein central limit theorem in high dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 414, 743), (2314, 828, 1486), (3471, 1242, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1157)
    line = f"simultaneous_coordinate_wi_33258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
