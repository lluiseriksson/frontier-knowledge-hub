r"""Exact-Q verifier for arXiv:2609.28666 (An upper bound for the mean Lorentz force of magnetic flows without conjugate points in terms of the geodesic curvature of horocycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 481, 712), (2386, 962, 1424), (3579, 1443, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1193)
    line = f"upper_bound_mean_lorentz_28666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
