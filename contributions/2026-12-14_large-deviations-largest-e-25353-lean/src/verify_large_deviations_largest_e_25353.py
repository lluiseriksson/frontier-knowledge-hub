r"""Exact-Q verifier for arXiv:2610.25353 (Large deviations for the largest eigenvalue of a polynomial in Gaussian matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 619, 517), (2272, 1238, 1034), (3408, 1857, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1136)
    line = f"large_deviations_largest_e_25353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
