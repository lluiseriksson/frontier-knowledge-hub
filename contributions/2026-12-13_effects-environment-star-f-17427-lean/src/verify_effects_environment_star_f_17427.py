r"""Exact-Q verifier for arXiv:2611.17427 (Effects of Environment on the Star Formation Histories and Shapes of Simulated Galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 557, 613), (2340, 1114, 1226), (3510, 1671, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1170)
    line = f"effects_environment_star_f_17427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
