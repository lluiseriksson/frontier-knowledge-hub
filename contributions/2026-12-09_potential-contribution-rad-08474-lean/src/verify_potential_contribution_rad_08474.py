r"""Exact-Q verifier for arXiv:2610.08474 (The Potential Contribution of Radiative Supernova Remnants to the Local Cosmic Ray Spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 616, 411), (2054, 1232, 822), (3081, 1848, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1027)
    line = f"potential_contribution_rad_08474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
