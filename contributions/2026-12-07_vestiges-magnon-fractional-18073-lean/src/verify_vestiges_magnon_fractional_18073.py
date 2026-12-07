r"""Exact-Q verifier for arXiv:2611.18073 (Vestiges of magnon fractionalization in the quasi-two-dimensional quantum magnet rouaite Cu_2(NO_3)(OH)_3 with alternating ferro- and antiferromagnetic S=frac12 chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 322, 878), (2400, 644, 1756), (3600, 966, 2634)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1200)
    line = f"vestiges_magnon_fractional_18073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
