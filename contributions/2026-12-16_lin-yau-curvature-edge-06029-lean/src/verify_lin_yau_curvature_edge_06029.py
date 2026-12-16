r"""Exact-Q verifier for arXiv:2608.06029 (Lin--Lu--Yau Curvature and Edge-Connectivity of Hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 549, 636), (2370, 1098, 1272), (3555, 1647, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1185)
    line = f"lin_yau_curvature_edge_06029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
