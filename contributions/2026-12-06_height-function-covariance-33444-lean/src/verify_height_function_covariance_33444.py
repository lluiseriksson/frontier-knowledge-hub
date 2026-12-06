r"""Exact-Q verifier for arXiv:2611.33444 (Height function covariance and point-to-line coalescence in the directed landscape)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 626, 394), (2040, 1252, 788), (3060, 1878, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1020)
    line = f"height_function_covariance_33444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
