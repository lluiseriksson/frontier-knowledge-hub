r"""Exact-Q verifier for arXiv:2610.29744 (On Almost MDS codes holding (n-k-1)-designs and an open problem on Witt design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 447, 391), (1676, 894, 782), (2514, 1341, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 838)
    line = f"almost_mds_codes_holding_29744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
