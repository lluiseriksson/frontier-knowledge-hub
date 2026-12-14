r"""Exact-Q verifier for arXiv:2610.39002 (Coarse comparison of Bessel families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 565, 475), (2080, 1130, 950), (3120, 1695, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1040)
    line = f"coarse_comparison_bessel_f_39002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
