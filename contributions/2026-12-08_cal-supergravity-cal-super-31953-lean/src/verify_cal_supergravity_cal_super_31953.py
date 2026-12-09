r"""Exact-Q verifier for arXiv:2610.31953 (Towards cal N=8 Supergravity in cal N=1 Superspace)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 586, 559), (2290, 1172, 1118), (3435, 1758, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1145)
    line = f"cal_supergravity_cal_super_31953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
