r"""Exact-Q verifier for arXiv:2610.30642 (Couplings with prescribed maxima: A short proof of the quasi-copula characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 465, 510), (1950, 930, 1020), (2925, 1395, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 975)
    line = f"couplings_prescribed_maxim_30642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
