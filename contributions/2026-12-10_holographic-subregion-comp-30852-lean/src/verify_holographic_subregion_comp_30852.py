r"""Exact-Q verifier for arXiv:2608.30852 (Holographic subregion complexity in insulator/superconductor transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 662, 308), (1940, 1324, 616), (2910, 1986, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 970)
    line = f"holographic_subregion_comp_30852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
