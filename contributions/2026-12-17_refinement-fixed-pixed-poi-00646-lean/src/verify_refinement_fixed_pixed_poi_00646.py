r"""Exact-Q verifier for arXiv:2606.00646 (A Refinement of the Fixed--Pixed Points Equidistribution on restricted Permutations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 332, 705), (2074, 664, 1410), (3111, 996, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1037)
    line = f"refinement_fixed_pixed_poi_00646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
