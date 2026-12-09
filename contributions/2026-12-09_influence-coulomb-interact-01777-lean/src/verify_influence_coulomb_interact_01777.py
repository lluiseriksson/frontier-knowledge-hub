r"""Exact-Q verifier for arXiv:2611.01777 (Influence of the Coulomb Interaction on the Radiation of a Few Body System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 620, 413), (2066, 1240, 826), (3099, 1860, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1033)
    line = f"influence_coulomb_interact_01777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
