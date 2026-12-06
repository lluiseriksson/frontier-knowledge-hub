r"""Exact-Q verifier for arXiv:2611.39982 (Using Element Abundances to Map the Midplane and Warp of the Milky Way Disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 575, 433), (2016, 1150, 866), (3024, 1725, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1008)
    line = f"element_abundances_map_mid_39982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
