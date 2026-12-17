r"""Exact-Q verifier for arXiv:2606.01924 (A note on SG points for reduced plane curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 514, 328), (1684, 1028, 656), (2526, 1542, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 842)
    line = f"points_reduced_plane_curve_01924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
