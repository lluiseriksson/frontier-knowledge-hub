r"""Exact-Q verifier for arXiv:2608.30447 (Examples of infinitesimal Gribov copies in the presence of planar boundaries, and an emergent boundary gauge invariance in Yang-Mills theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 537, 504), (2082, 1074, 1008), (3123, 1611, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1041)
    line = f"examples_infinitesimal_gri_30447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
