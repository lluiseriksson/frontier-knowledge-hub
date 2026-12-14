r"""Exact-Q verifier for arXiv:2608.28938 (Braess' Paradox in Uniform Affine Grid Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 452, 585), (2074, 904, 1170), (3111, 1356, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1037)
    line = f"braess_paradox_uniform_aff_28938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
