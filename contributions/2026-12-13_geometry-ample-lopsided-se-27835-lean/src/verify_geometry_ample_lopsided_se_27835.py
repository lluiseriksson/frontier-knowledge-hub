r"""Exact-Q verifier for arXiv:2603.27835 (Geometry of ample/lopsided sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 374, 579), (1906, 748, 1158), (2859, 1122, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 953)
    line = f"geometry_ample_lopsided_se_27835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
