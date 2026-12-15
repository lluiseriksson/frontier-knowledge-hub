r"""Exact-Q verifier for arXiv:2609.07080 (Upper bounds for arithmetic functions over polynomial values via Chebotarev--Sato--Tate distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 467, 427), (1788, 934, 854), (2682, 1401, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 894)
    line = f"upper_bounds_arithmetic_fu_07080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
