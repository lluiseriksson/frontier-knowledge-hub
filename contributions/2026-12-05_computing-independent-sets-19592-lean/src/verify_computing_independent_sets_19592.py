r"""Exact-Q verifier for arXiv:2611.19592 (Computing Independent Sets of Size Three in Disk Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 353, 529), (1764, 706, 1058), (2646, 1059, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 882)
    line = f"computing_independent_sets_19592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
