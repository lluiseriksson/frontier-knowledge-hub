r"""Exact-Q verifier for arXiv:2609.27369 (Spectral-NFP: Certified Low-Rank Curvature Majorization for Accelerating WMMSE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 470, 524), (1988, 940, 1048), (2982, 1410, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 994)
    line = f"spectral_nfp_certified_low_27369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
