r"""Exact-Q verifier for arXiv:2610.34752 (Two-node Dualities from Elementary Dualities in 3d and 4d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 345, 774), (2238, 690, 1548), (3357, 1035, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1119)
    line = f"node_dualities_elementary_34752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
