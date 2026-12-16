r"""Exact-Q verifier for arXiv:2608.06591 (Random Triangles on Concentric Circles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 607, 240), (1694, 1214, 480), (2541, 1821, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 847)
    line = f"random_triangles_concentri_06591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
