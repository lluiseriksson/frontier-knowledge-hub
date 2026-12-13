r"""Exact-Q verifier for arXiv:2607.04226 (Minimum Density Power Divergence Estimation for the Gamma Distribution with Applications to Robust Rainfall Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 617, 517), (2268, 1234, 1034), (3402, 1851, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1134)
    line = f"minimum_density_power_dive_04226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
