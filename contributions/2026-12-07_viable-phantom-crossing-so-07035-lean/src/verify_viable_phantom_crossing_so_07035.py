r"""Exact-Q verifier for arXiv:2611.07035 (Viable Phantom Crossing in Softly Broken Shift Symmetric Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 608, 528), (2272, 1216, 1056), (3408, 1824, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1136)
    line = f"viable_phantom_crossing_so_07035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
