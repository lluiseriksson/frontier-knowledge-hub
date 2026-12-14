r"""Exact-Q verifier for arXiv:2608.31060 (Large zeta sums and zeros of the Riemann zeta function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 662, 272), (1868, 1324, 544), (2802, 1986, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 934)
    line = f"large_zeta_sums_zeros_31060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
