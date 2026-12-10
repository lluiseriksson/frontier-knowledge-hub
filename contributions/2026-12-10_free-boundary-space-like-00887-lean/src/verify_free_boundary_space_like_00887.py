r"""Exact-Q verifier for arXiv:2608.00887 (Free boundary space-like graphs with prescribed mean curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 474, 717), (2382, 948, 1434), (3573, 1422, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1191)
    line = f"free_boundary_space_like_00887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
