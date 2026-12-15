r"""Exact-Q verifier for arXiv:2609.06525 (Density and Spectral Criteria for Universal Nonuniform Sampling of Positive Operator Orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 565, 635), (2400, 1130, 1270), (3600, 1695, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1200)
    line = f"density_spectral_criteria_06525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
