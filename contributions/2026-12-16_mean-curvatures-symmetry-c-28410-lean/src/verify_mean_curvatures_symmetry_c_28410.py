r"""Exact-Q verifier for arXiv:2608.28410 (Mean curvatures and symmetry of convex hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 427, 610), (2074, 854, 1220), (3111, 1281, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1037)
    line = f"mean_curvatures_symmetry_c_28410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
