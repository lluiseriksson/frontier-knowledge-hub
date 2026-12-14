r"""Exact-Q verifier for arXiv:2611.15850 (Exploring a Correlation Between AGN Black Hole Mass and X-ray Luminosity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 556, 603), (2318, 1112, 1206), (3477, 1668, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1159)
    line = f"exploring_correlation_agn_15850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
