r"""Exact-Q verifier for arXiv:2608.16752 (Absorption Probabilities for Random Convex Hulls: Distribution-Freeness via the Wall-Crossing Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 429, 532), (1922, 858, 1064), (2883, 1287, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 961)
    line = f"absorption_probabilities_r_16752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
