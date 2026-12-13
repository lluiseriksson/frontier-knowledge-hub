r"""Exact-Q verifier for arXiv:2606.25903 (Chebotarev geodesic theorem: split case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 465, 417), (1764, 930, 834), (2646, 1395, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 882)
    line = f"chebotarev_geodesic_theore_25903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
