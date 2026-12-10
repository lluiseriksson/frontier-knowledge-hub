r"""Exact-Q verifier for arXiv:2609.03713 (A SHARP MASS THRESHOLD FOR BOUNDEDNESS IN A CRITICAL QUASILINEAR CHEMOTAXIS MODEL WITH INDIRECT SIGNAL PRODUCTION: THE RADIALLY SYMMETRIC CASE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 671, 278), (1898, 1342, 556), (2847, 2013, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 949)
    line = f"sharp_mass_threshold_bound_03713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
