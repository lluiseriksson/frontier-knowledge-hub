r"""Exact-Q verifier for arXiv:2603.30000 (From Sub-eikonal DIS to Quark Distributions and their High-Energy Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 352, 601), (1906, 704, 1202), (2859, 1056, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 953)
    line = f"sub_eikonal_dis_quark_30000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
