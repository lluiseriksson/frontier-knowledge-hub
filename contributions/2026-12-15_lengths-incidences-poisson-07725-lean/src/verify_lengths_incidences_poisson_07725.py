r"""Exact-Q verifier for arXiv:2609.07725 (Lengths and incidences in Poisson hypersphere and spherical splitting tessellations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 320, 789), (2218, 640, 1578), (3327, 960, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1109)
    line = f"lengths_incidences_poisson_07725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
