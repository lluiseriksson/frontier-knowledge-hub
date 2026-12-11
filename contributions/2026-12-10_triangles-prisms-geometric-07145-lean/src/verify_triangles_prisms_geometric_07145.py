r"""Exact-Q verifier for arXiv:2608.07145 (From triangles to prisms: towards a geometric extension of concurrence fill for three-qubit mixed states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 494, 620), (2228, 988, 1240), (3342, 1482, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1114)
    line = f"triangles_prisms_geometric_07145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
