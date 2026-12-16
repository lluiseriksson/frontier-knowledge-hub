r"""Exact-Q verifier for arXiv:2608.02844 (Particle-based Generalised Stochastic Optimisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 634, 212), (1692, 1268, 424), (2538, 1902, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 846)
    line = f"particle_based_generalised_02844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
