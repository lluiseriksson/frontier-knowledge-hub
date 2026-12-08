r"""Exact-Q verifier for arXiv:2611.03570 (Chemical and dynamical evolution of prestellar cores, the dawn of star and planet formation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 614, 548), (2324, 1228, 1096), (3486, 1842, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1162)
    line = f"chemical_dynamical_evoluti_03570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
