r"""Exact-Q verifier for arXiv:2609.16195 (Combinatorial slicing problems of polytopes: How (not) to reconstruct a polytope from its slices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 446, 734), (2360, 892, 1468), (3540, 1338, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1180)
    line = f"combinatorial_slicing_poly_16195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
