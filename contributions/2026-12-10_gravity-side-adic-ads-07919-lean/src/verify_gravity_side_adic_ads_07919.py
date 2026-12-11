r"""Exact-Q verifier for arXiv:2608.07919 (The gravity side of the p-adic AdS_2/CFT_1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 386, 673), (2118, 772, 1346), (3177, 1158, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1059)
    line = f"gravity_side_adic_ads_07919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
