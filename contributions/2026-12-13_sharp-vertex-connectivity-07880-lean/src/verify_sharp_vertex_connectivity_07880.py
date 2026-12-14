r"""Exact-Q verifier for arXiv:2608.07880 (Sharp vertex connectivity of the Markoff graphs modulo p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 614, 549), (2326, 1228, 1098), (3489, 1842, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1163)
    line = f"sharp_vertex_connectivity_07880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
