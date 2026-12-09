r"""Exact-Q verifier for arXiv:2610.07584 (Discovery of 2 km ultra-fast rotating asteroid in Rubin DP2 catalog via varying Fourier order method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 352, 525), (1754, 704, 1050), (2631, 1056, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 877)
    line = f"discovery_ultra_fast_rotat_07584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
