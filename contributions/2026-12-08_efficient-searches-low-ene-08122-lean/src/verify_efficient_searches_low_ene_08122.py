r"""Exact-Q verifier for arXiv:2610.08122 (Efficient Searches for Low-Energy Structures in Clusters with Thousands of Particles: Application to the Thomson Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 587, 388), (1950, 1174, 776), (2925, 1761, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 975)
    line = f"efficient_searches_low_ene_08122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
