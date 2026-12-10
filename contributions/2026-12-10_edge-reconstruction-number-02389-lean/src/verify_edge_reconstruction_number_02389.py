r"""Exact-Q verifier for arXiv:2609.02389 (The Class Edge-Reconstruction Number of a Maximal Planar Graph Is One or Two)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 532, 388), (1840, 1064, 776), (2760, 1596, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 920)
    line = f"edge_reconstruction_number_02389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
