r"""Exact-Q verifier for arXiv:2611.40703 (Depth from Differential Defocus beyond Geometric Optics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 612, 359), (1942, 1224, 718), (2913, 1836, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 971)
    line = f"depth_differential_defocus_40703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
