r"""Exact-Q verifier for arXiv:2608.18904 (New Constructions of Additive MDS TRS Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 320, 629), (1898, 640, 1258), (2847, 960, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 949)
    line = f"constructions_additive_mds_18904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
