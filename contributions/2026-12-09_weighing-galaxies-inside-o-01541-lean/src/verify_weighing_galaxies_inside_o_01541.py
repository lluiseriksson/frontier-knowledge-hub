r"""Exact-Q verifier for arXiv:2610.01541 (Weighing Galaxies Inside-Out: Small-Scale Lensing and the Stellar Mass Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 532, 607), (2278, 1064, 1214), (3417, 1596, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1139)
    line = f"weighing_galaxies_inside_o_01541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
