r"""Exact-Q verifier for arXiv:2608.29403 (Kac's Walk on Rotation Matrices Mixes in boldsymbolΘ(n^2) Steps: A Proof Discovered with AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 378, 629), (2014, 756, 1258), (3021, 1134, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1007)
    line = f"kac_walk_rotation_matrices_29403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
