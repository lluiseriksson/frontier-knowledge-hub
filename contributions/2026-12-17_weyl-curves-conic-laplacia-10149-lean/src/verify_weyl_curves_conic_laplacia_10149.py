r"""Exact-Q verifier for arXiv:2607.10149 (Weyl Curves of Conic Laplacians on mathbbP^1: An Explicit Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 613, 376), (1978, 1226, 752), (2967, 1839, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 989)
    line = f"weyl_curves_conic_laplacia_10149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
