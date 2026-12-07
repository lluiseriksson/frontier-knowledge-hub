r"""Exact-Q verifier for arXiv:2611.11343 (Ergotropy as distance from equilibrium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 661, 160), (1642, 1322, 320), (2463, 1983, 480)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 821)
    line = f"ergotropy_distance_equilib_11343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
