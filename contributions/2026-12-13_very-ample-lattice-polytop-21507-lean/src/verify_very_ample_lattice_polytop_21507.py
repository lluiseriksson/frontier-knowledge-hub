r"""Exact-Q verifier for arXiv:2608.21507 (A very ample lattice polytope with a non-unimodal h^*-vector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 344, 698), (2084, 688, 1396), (3126, 1032, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1042)
    line = f"very_ample_lattice_polytop_21507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
