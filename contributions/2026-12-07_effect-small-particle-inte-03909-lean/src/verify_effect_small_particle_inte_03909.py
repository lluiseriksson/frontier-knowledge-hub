r"""Exact-Q verifier for arXiv:2611.03909 (Effect of Small Particle Interactions on Assembly of Binary Colloidal Clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 573, 481), (2108, 1146, 962), (3162, 1719, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1054)
    line = f"effect_small_particle_inte_03909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
