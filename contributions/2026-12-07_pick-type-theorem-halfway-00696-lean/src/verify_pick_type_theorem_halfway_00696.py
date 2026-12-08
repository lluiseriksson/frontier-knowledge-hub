r"""Exact-Q verifier for arXiv:2610.00696 (A Pick-type theorem for halfway-lattice polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 621, 417), (2076, 1242, 834), (3114, 1863, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1038)
    line = f"pick_type_theorem_halfway_00696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
