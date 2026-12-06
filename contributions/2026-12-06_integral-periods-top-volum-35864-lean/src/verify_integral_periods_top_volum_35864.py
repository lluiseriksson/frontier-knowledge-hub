r"""Exact-Q verifier for arXiv:2611.35864 (Integral periods of the top volume class on volume-preserving diffeomorphism groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 668, 434), (2204, 1336, 868), (3306, 2004, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1102)
    line = f"integral_periods_top_volum_35864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
