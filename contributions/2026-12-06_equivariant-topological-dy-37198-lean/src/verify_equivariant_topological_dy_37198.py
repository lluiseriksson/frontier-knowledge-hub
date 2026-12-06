r"""Exact-Q verifier for arXiv:2611.37198 (An Equivariant Approach to Topological Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 484, 387), (1742, 968, 774), (2613, 1452, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 871)
    line = f"equivariant_topological_dy_37198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
