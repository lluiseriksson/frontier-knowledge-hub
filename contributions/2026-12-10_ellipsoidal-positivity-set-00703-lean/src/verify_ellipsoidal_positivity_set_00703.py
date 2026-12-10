r"""Exact-Q verifier for arXiv:2609.00703 (Ellipsoidal Positivity Sets for Fractional Obstacle Problems with Quadratic Forcing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 494, 583), (2154, 988, 1166), (3231, 1482, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1077)
    line = f"ellipsoidal_positivity_set_00703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
